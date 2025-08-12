CREATE TABLE gps_positions (
    id SERIAL PRIMARY KEY,
    timestamp BIGINT,
    lat DOUBLE PRECISION,
    lon DOUBLE PRECISION,
    alt DOUBLE PRECISION,
    satellites_used INTEGER,
    fix_type INTEGER
);

CREATE TABLE local_positions (
    id SERIAL PRIMARY KEY,
    timestamp BIGINT,
    x DOUBLE PRECISION,
    y DOUBLE PRECISION,
    z DOUBLE PRECISION,
    vx DOUBLE PRECISION,
    vy DOUBLE PRECISION,
    vz DOUBLE PRECISION,
    heading DOUBLE PRECISION
);

CREATE TABLE attitudes (
    id SERIAL PRIMARY KEY,
    timestamp BIGINT,
    roll DOUBLE PRECISION,
    pitch DOUBLE PRECISION,
    yaw DOUBLE PRECISION
);

CREATE TABLE statuses (
    id SERIAL PRIMARY KEY,
    timestamp BIGINT,
    arming_state INTEGER,
    nav_state INTEGER,
    failsafe BOOLEAN
);
