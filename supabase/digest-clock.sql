-- FOR HIDDE TO PASTE in the Supabase SQL editor (2026-12-01). Safe to run twice.
--
-- THE DAILY DIGEST ON SUPABASE'S CLOCK (2026-12-01). GitHub delivered
-- data-digest.yml's first morning cron at 07:40 to 10:00 UTC on most days
-- from 2026-11-22, so the digest was never ready when Hidde sat down and a
-- session had to start it by hand and wait 20 minutes. Like knock-clock.sql,
-- pg_cron asks GitHub for the run: four knocks, 00:25 to 03:25 UTC, each with
-- knock=true so the workflow's gate turns every knock after the first into a
-- no-op. GitHub's own crons stay as the backup. Uses the same vault token.
-- Carries nothing about anyone.
--
-- Revert: select cron.unschedule('digest-clock');

create or replace function public.digest_knock()
returns void language plpgsql security definer set search_path = public, extensions as $$
declare tok text;
begin
  select decrypted_secret into tok from vault.decrypted_secrets where name = 'github_dispatch_token' limit 1;
  if tok is null then return; end if;
  perform net.http_post(
    url := 'https://api.github.com/repos/Ancient-Trees-Org/ancienttrees/actions/workflows/data-digest.yml/dispatches',
    body := jsonb_build_object('ref', 'main', 'inputs', jsonb_build_object('knock', 'true')),
    headers := jsonb_build_object('Authorization', 'Bearer ' || tok, 'Accept', 'application/vnd.github+json',
      'X-GitHub-Api-Version', '2022-11-28', 'User-Agent', 'ancienttrees-digest', 'Content-Type', 'application/json'));
end; $$;
revoke all on function public.digest_knock() from public, anon, authenticated;
select cron.unschedule(jobid) from cron.job where jobname = 'digest-clock';
select cron.schedule('digest-clock', '25 0,1,2,3 * * *', $$ select public.digest_knock() $$);
