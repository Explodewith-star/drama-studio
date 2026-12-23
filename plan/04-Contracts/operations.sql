-- Optional local reconciliation, never apply to ArcReel's own tables.
PRAGMA foreign_keys=ON;
BEGIN;
CREATE TABLE operations(
  operation_id TEXT PRIMARY KEY NOT NULL, request_sha TEXT NOT NULL UNIQUE CHECK(length(request_sha)=64),
  shot_key TEXT NOT NULL, revision TEXT NOT NULL, created_utc TEXT NOT NULL, updated_utc TEXT NOT NULL,
  platform_task TEXT, service_instance TEXT, prompt_id TEXT, asset_version TEXT, result_sha TEXT,
  state TEXT NOT NULL CHECK(state IN ('prepared','submitted','running','checking','uncertain','ready','failed','stale')),
  UNIQUE(service_instance,prompt_id),
  CHECK(prompt_id IS NULL OR service_instance IS NOT NULL),
  CHECK(state!='ready' OR (result_sha IS NOT NULL AND length(result_sha)=64 AND asset_version IS NOT NULL)));
CREATE UNIQUE INDEX single_slot ON operations((1)) WHERE state IN ('prepared','submitted','running','checking','uncertain');
CREATE TABLE receipts(seq INTEGER PRIMARY KEY,operation_id TEXT NOT NULL REFERENCES operations(operation_id),
  at_utc TEXT NOT NULL, actor TEXT NOT NULL, state TEXT NOT NULL, evidence_rel TEXT NOT NULL);
COMMIT;
