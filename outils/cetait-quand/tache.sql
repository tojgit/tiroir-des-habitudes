-- Toutes les 15 minutes, s'il y a au moins un appareil abonné : la fonction cetait-quand-rappels envoie ce qui est dû.
-- Même secret que les rappels de Séances (rappels_cron, dans le vault).
select cron.schedule('rappels-cetait-quand', '*/15 * * * *', $$ select net.http_post(
  url := 'https://hixtbrwowdwakgfgfudy.supabase.co/functions/v1/cetait-quand-rappels',
  headers := jsonb_build_object('Content-Type','application/json','x-cle',(select decrypted_secret from vault.decrypted_secrets where name='rappels_cron')),
  body := '{"action":"envoi"}'::jsonb, timeout_milliseconds := 20000) where exists (select 1 from public.cq_rappels) $$);
