-- PostgreSQL design baseline. Apply through reviewed staged migrations in a new test DB.
BEGIN;
CREATE SCHEMA drama;
SET LOCAL search_path = drama, pg_catalog;
-- S3. Series ID identifies a single work and branch.
CREATE TABLE series(id text PRIMARY KEY, project text NOT NULL, branch text NOT NULL,
    head bigint NOT NULL DEFAULT 0 CHECK(head>=0), UNIQUE(project,branch));
CREATE TABLE proposal(
    series_id text REFERENCES series(id), id text NOT NULL, base_revision bigint NOT NULL,
    request_sha char(64) NOT NULL, changes jsonb NOT NULL CHECK(jsonb_typeof(changes)='array'),
    state text NOT NULL CHECK(state IN ('pending','approved','rejected')),
    revision bigint, reviewer text, reason text, created_at timestamptz NOT NULL DEFAULT now(),
    decided_at timestamptz, PRIMARY KEY(series_id,id), UNIQUE(series_id,revision),
    CHECK ((state='approved')=(revision IS NOT NULL)),
    CHECK (state='pending' OR (reviewer IS NOT NULL AND decided_at IS NOT NULL)));
CREATE TABLE transition(
    series_id text NOT NULL, revision bigint NOT NULL, view_id text NOT NULL,
    subject text NOT NULL, field_name text NOT NULL, pos bigint NOT NULL CHECK(pos>0),
    occurrence bigint, op text NOT NULL CHECK(op IN ('set','end','withdraw')),
    attitude text NOT NULL CHECK(attitude IN ('fact','believes','suspects','plan')),
    val text, evidence jsonb NOT NULL, PRIMARY KEY(series_id,view_id,subject,field_name,pos,revision),
    FOREIGN KEY(series_id,revision) REFERENCES proposal(series_id,revision),
    CHECK (attitude <> 'plan' OR view_id='director'), CHECK ((op='set')=(val IS NOT NULL)));
CREATE INDEX transition_asof ON transition(series_id,view_id,pos,revision);
CREATE TABLE context_snapshot(series_id text REFERENCES series(id), id text NOT NULL,
    view_id text NOT NULL, at_pos bigint NOT NULL, revision bigint NOT NULL,
    policy_rev text NOT NULL, private_items jsonb NOT NULL, created_at timestamptz NOT NULL DEFAULT now(),
    PRIMARY KEY(series_id,id));
CREATE TABLE outbox(series_id text REFERENCES series(id), operation_id text NOT NULL,
    payload_sha char(64) NOT NULL, kind text NOT NULL, payload jsonb NOT NULL,
    state text NOT NULL CHECK(state IN ('pending','sent','confirmed','uncertain','failed')),
    receipt jsonb, created_at timestamptz DEFAULT now(), PRIMARY KEY(series_id,operation_id));
-- S4. A graph_rev is immutable once an impact plan is approved.
CREATE TABLE node(series_id text REFERENCES series(id), graph_rev bigint, node_id text,
    object_id text NOT NULL, object_rev text NOT NULL, kind text NOT NULL,
    metadata jsonb NOT NULL, PRIMARY KEY(series_id,graph_rev,node_id));
CREATE TABLE usage_ref(series_id text, graph_rev bigint, node_id text, context_id text,
    view_id text NOT NULL, subject text NOT NULL, field_name text NOT NULL,
    lo bigint NOT NULL, hi bigint, negative boolean NOT NULL DEFAULT false,
    PRIMARY KEY(series_id,graph_rev,node_id,context_id,view_id,subject,field_name,lo),
    CHECK(hi IS NULL OR lo<hi),
    FOREIGN KEY(series_id,graph_rev,node_id) REFERENCES node(series_id,graph_rev,node_id),
    FOREIGN KEY(series_id,context_id) REFERENCES context_snapshot(series_id,id));
CREATE INDEX facts_used ON usage_ref(series_id,view_id,subject,field_name,lo);
CREATE TABLE edge(series_id text,graph_rev bigint,src text,dst text,rule text,
    evidence jsonb NOT NULL,PRIMARY KEY(series_id,graph_rev,src,dst,rule), CHECK(src<>dst),
    FOREIGN KEY(series_id,graph_rev,src) REFERENCES node(series_id,graph_rev,node_id),
    FOREIGN KEY(series_id,graph_rev,dst) REFERENCES node(series_id,graph_rev,node_id));
CREATE INDEX reverse_edge ON edge(series_id,graph_rev,dst);
CREATE TABLE impact(series_id text REFERENCES series(id), id text, graph_rev bigint NOT NULL,
    from_revision bigint NOT NULL, to_revision bigint NOT NULL, digest char(64) NOT NULL,
    decisions jsonb NOT NULL, status text NOT NULL, reviewer text, PRIMARY KEY(series_id,id));
-- S5. Require approved references in the application transaction.
CREATE TABLE batch(series_id text REFERENCES series(id),id text, plan_digest char(64) NOT NULL,
    snapshot jsonb NOT NULL,reviewer text,state text NOT NULL CHECK(state IN
    ('draft','approved','running','paused','reviewing','sealed')), PRIMARY KEY(series_id,id));
CREATE TABLE review(series_id text,batch_id text,review_id text,node_ref text NOT NULL,
    target_digest char(64) NOT NULL,decision text NOT NULL, reviewer text NOT NULL, evidence jsonb NOT NULL,
    at_utc timestamptz DEFAULT now(), PRIMARY KEY(series_id,batch_id,review_id),
    FOREIGN KEY(series_id,batch_id) REFERENCES batch(series_id,id));
CREATE TABLE delivery(series_id text,batch_id text NOT NULL,episode_id text,release_no integer,
    manifest_sha char(64) NOT NULL,manifest jsonb NOT NULL,review_id text NOT NULL,
    at_utc timestamptz DEFAULT now(),PRIMARY KEY(series_id,episode_id,release_no),
    FOREIGN KEY(series_id,batch_id,review_id) REFERENCES review(series_id,batch_id,review_id));
COMMIT;
