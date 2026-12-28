// « C'était quand ? » : fonction Supabase « cetait-quand-rappels » (verify_jwt désactivé, l'appli peut l'appeler sans compte).
// Enregistrer, couper ou essayer les rappels d'un appareil, et les envoyer (action « envoi », toutes les 15 minutes par
// pg_cron, avec l'en-tête x-cle = secret rappels_cron du vault). Elle ne connaît que des numéros de choses et des dates.
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!, { auth: { persistSession: false } });
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "authorization, apikey, content-type", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const rep = (corps: unknown, status = 200) => new Response(JSON.stringify(corps), { status, headers: { ...CORS, "Content-Type": "application/json" } });

let config: Record<string, string> | null = null;
async function lireConfig() {
  if (config) return config;
  const { data, error } = await db.rpc("rappels_config");
  if (error) throw error;
  const c: Record<string, string> = Object.fromEntries((data ?? []).map((r: { nom: string; valeur: string }) => [r.nom, r.valeur]));
  webpush.setVapidDetails("https://tiroirdeshabitudes.com", c.rappels_vapid_public, c.rappels_vapid_prive);
  return config = c;
}

type Du = { i: string; le: string };
type Ligne = { endpoint: string; p256dh: string; auth: string; minute: number; tz: string; dus: Du[]; faits: string[]; envoye_le: string | null };

// Seulement les services de notification des navigateurs : la fonction ne peut pas servir à appeler une autre adresse
const SERVICES = ["fcm.googleapis.com", ".push.services.mozilla.com", ".push.apple.com", ".notify.windows.com"];
function endpointOk(e: string) {
  try {
    const u = new URL(e);
    return e.length < 1200 && u.protocol === "https:" && !u.port && !u.username && SERVICES.some((s) => s[0] === "." ? u.hostname.endsWith(s) : u.hostname === s);
  } catch { return false; }
}
// Renvoie "ok", "parti" (abonnement expiré, à supprimer) ou "erreur"
async function envoyer(l: Pick<Ligne, "endpoint" | "p256dh" | "auth">, corps: unknown) {
  await lireConfig();
  try {
    await webpush.sendNotification({ endpoint: l.endpoint, keys: { p256dh: l.p256dh, auth: l.auth } }, JSON.stringify(corps), { TTL: 4 * 3600, urgency: "normal", timeout: 8000 });
    return "ok";
  } catch (e) {
    const code = (e as { statusCode?: number }).statusCode;
    if (code === 404 || code === 410) return "parti";
    console.error("push", code, String((e as Error).message ?? e));
    return "erreur";
  }
}
function maintenant(tz: string) {
  const p = Object.fromEntries(new Intl.DateTimeFormat("en-CA", { timeZone: tz, year: "numeric", month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit", hourCycle: "h23" })
    .formatToParts(new Date()).map((x) => [x.type, x.value]));
  return { date: `${p.year}-${p.month}-${p.day}`, minute: Number(p.hour) * 60 + Number(p.minute) };
}
const fuseauOk = (tz: string) => { try { new Intl.DateTimeFormat("fr", { timeZone: tz }); return tz.length < 64; } catch { return false; } };

async function envoi() {
  let envoyes = 0, partis = 0;
  const traiter = async (l: Ligne) => {
    const m = maintenant(l.tz), ecart = m.minute - l.minute;
    // Une seule notification par jour, dans l'heure qui suit celle choisie
    if (ecart < 0 || ecart >= 60 || l.envoye_le === m.date) return;
    const dus = l.dus.filter((d) => d.le <= m.date && !l.faits.includes(d.i + ":" + d.le));
    if (!dus.length) return;
    const r = await envoyer(l, { ids: dus.slice(0, 40).map((d) => d.i) });
    if (r === "ok") {
      envoyes++;
      // Chaque chose est rappelée une seule fois par cycle : on oublie les cycles terminés, on ajoute ceux de ce soir
      const faits = l.dus.map((d) => d.i + ":" + d.le).filter((x) => l.faits.includes(x) || dus.some((d) => d.i + ":" + d.le === x));
      await db.from("cq_rappels").update({ envoye_le: m.date, faits }).eq("endpoint", l.endpoint);
    } else if (r === "parti") { partis++; await db.from("cq_rappels").delete().eq("endpoint", l.endpoint); }
  };
  for (let apres = "";;) {
    const { data, error } = await db.from("cq_rappels").select("endpoint,p256dh,auth,minute,tz,dus,faits,envoye_le").gt("endpoint", apres).order("endpoint").limit(500);
    if (error) throw error;
    for (let i = 0; i < data.length; i += 20) await Promise.allSettled((data as Ligne[]).slice(i, i + 20).map(traiter));
    if (data.length < 500) return { envoyes, partis };
    apres = data[data.length - 1].endpoint;
  }
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method !== "POST") return rep({ erreur: "POST attendu" }, 405);
  // deno-lint-ignore no-explicit-any
  let b: any;
  try { b = await req.json(); } catch { return rep({ erreur: "JSON invalide" }, 400); }
  try {
    if (b?.action === "envoi") {
      const cle = (await lireConfig()).rappels_cron;
      return cle && req.headers.get("x-cle") === cle ? rep(await envoi()) : rep({ erreur: "interdit" }, 401);
    }
    const endpoint = String(b?.sub?.endpoint ?? b?.endpoint ?? "");
    if (!endpointOk(endpoint)) return rep({ erreur: "abonnement invalide" }, 400);

    if (b.action === "enregistrer") {
      const minute = Number(b.minute), tz = String(b.tz || "Europe/Paris"), p256dh = String(b.sub?.keys?.p256dh ?? ""), auth = String(b.sub?.keys?.auth ?? "");
      const dus = (Array.isArray(b.dus) ? b.dus : []).slice(0, 500).filter((d: Du) => /^[0-9a-f-]{36}$/.test(d?.i) && /^\d{4}-\d{2}-\d{2}$/.test(d?.le)).map((d: Du) => ({ i: d.i, le: d.le }));
      if (!Number.isInteger(minute) || minute < 0 || minute > 1439 || !fuseauOk(tz) || !p256dh || !auth || p256dh.length >= 200 || auth.length >= 100) return rep({ erreur: "réglage invalide" }, 400);
      // faits et envoye_le ne sont pas touchés : rouvrir l'appli ne refait pas partir un rappel
      const { error } = await db.from("cq_rappels").upsert({ endpoint, p256dh, auth, minute, tz, dus, maj_le: new Date().toISOString() });
      if (error) throw error;
      return rep({ ok: true });
    }
    if (b.action === "supprimer") {
      const { error } = await db.from("cq_rappels").delete().eq("endpoint", endpoint);
      if (error) throw error;
      return rep({ ok: true });
    }
    if (b.action === "essai") {
      const { data } = await db.from("cq_rappels").select("endpoint,p256dh,auth").eq("endpoint", endpoint).maybeSingle();
      if (!data) return rep({ erreur: "abonnement inconnu" }, 404);
      const r = await envoyer(data, { essai: true });
      if (r === "parti") await db.from("cq_rappels").delete().eq("endpoint", endpoint);
      return rep({ ok: r === "ok", resultat: r });
    }
    return rep({ erreur: "action inconnue" }, 400);
  } catch (e) {
    console.error(e);
    return rep({ erreur: "erreur du serveur" }, 500);
  }
});
