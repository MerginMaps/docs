---
description: These migration guides are here to help you migrate your Mergin Maps CE or Mergin Maps EE to the latest server version.
---

# Upgrade

Migration guides are here to help you migrate your <CommunityPlatformNameLink /> or <EnterprisePlatformNameLink /> to the latest server version. <ServerCloudNameLink /> is always migrated to latest version by <MainPlatformName /> team. Read more about server platforms in [overview article](../).

::: warning
Migrations must be performed one by one and cannot be skipped.

Make sure to always back up your database data before doing a migration.
:::

[[toc]]

## From 2026.10.x to 2026.11.x {#migration-guide-from-2026-10-x-to-2026-11-x}

<MigrationType type="EE" />

The <EnterprisePlatformName /> 2026.11.x does not require any changes to the database schema. This release only contains security upgrades of the stack and images.

Perform the migration:

1. Clone or pull the <GitHubRepo id="MerginMaps/server/blob/2026.12.1/" desc="server repository" /> or download the <GitHubRepo id="MerginMaps/server/blob/2026.12.1/deployment" desc="deployment folder" /> and open the `/enterprise` folder.
   ```bash    
    $ cd server/deployment/enterprise
   ```

2. Adapt your existing `docker-compose.yml` file to the new version.

    - Upgrade the image tags of the server-related containers to the latest version tag `2026.11.1` in `docker-compose.yml`.
    - Pin `redis` image version to `redis:8.10.3` in `docker-compose.yml`.
    - Upgrade `proxy` image version to `nginx/nginx-unprivileged:1.30.7` in `docker-compose.yml`.
    - Upgrade `qgis_nginx` image version to `nginx/nginx-unprivileged:1.30.7` in `docker-compose.maps.yml`.

    These are the most important changes, but the new version may contain other changes too.

3. Compare your environment variables with the `.env.template` file and add any that are missing.

    ```bash
    # Blocks multiple failed logins from all clients
    LOGIN_HISTORY_EXCLUDED_USER_AGENTS=
    ```

## From 2025.7.x to 2026.11.x (CE) {#migration-guide-from-2025-7-x-to-2026-11-x-ce}

<MigrationType type="CE" />

Perform the migration:

1. Upgrade PostgreSQL to version 17.
   - When you are going to upgrade PostgreSQL, make sure you back up your database before proceeding.
    
    ```bash
    # Stop services so they do not handle any traffic
    docker compose stop server celery-beat celery-worker web proxy
    # Dump the existing database
    docker exec merginmaps-db pg_dump -U postgres -Fc postgres > mergin-pg14.dump

    # Stop all services
    docker compose -f docker-compose.yml down

    # Move the data directory to a PostgreSQL 14 backup folder
    mv mergin_db mergin_db-pg14

    # Change version of db container to Postgres 17 in docker compose file
    #db:
    #    image: postgres:17

    # Start the database container
    docker compose -f docker-compose.yml up -d db
    # Restore your data to the new PostgreSQL 17 database
    docker exec -i merginmaps-db pg_restore -U postgres -d postgres < mergin-pg14.dump
    ```

2. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
   ```

3. Clone or pull the <GitHubRepo id="MerginMaps/server/blob/2026.12.1/" desc="server repository" /> or download the <GitHubRepo id="MerginMaps/server/blob/2026.12.1/deployment" desc="deployment folder" /> and open the `/community` folder.
   ```bash    
    $ cd server/deployment/community
   ```

4. Adapt your existing `docker-compose.yml` file to the new version.

    - Upgrade the image tags of the server-related containers to the latest version tag `2026.11.1` in `docker-compose.yml`.
    - Upgrade `redis` image version to `redis:8.10.3` in `docker-compose.yml`.
    - Upgrade `proxy` image version to `nginx/nginx-unprivileged:1.30.7` in `docker-compose.yml`.

    These are the most important changes, but the new version may contain other changes too.

5. Double-check that the following environment variables are set in the `.prod.env` environment file. If any are missing, add them.
    ```bash
    # Generate a hash string using the following command (or similar):
    # LC_ALL=C tr -dc 'A-Za-z0-9' < /dev/urandom | head -c 32; echo
    # Add the content to the .prod.env file
    SECURITY_UNLOCK_SALT='<YOUR STRONG HASH>'
    # Leave this value empty
    LOGIN_HISTORY_EXCLUDED_USER_AGENTS=
    ```

6. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    ```

7. This release of the <MainPlatformName /> server removes a redundant database migration. If your database still references it, remove the reference directly from the `alembic_version` table, either with `psql` or in your favourite PostgreSQL client:
    ```bash
    $ docker exec merginmaps-db psql -U postgres -c "DELETE FROM alembic_version WHERE version_num='35af0c8be41e';"
    ```

8. Check that you are on the correct database migration version `b9ec9ab6694f`.
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    b9ec9ab6694f
    ```
    - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp b9ec9ab6694f
    ```

9. Run the database migration:

    ```bash
    $ docker exec merginmaps-server flask db upgrade head
    ```

## From 2025.7.x to 2026.10.x {#migration-guide-from-2025-7-x-to-2026-10-x}

<MigrationType type="EE" />

Mergin Maps EE Docker images are now available in a private Docker Hub repository. Previous versions were also available in the Amazon ECR registry, but images starting with version `2026.10.1` are no longer published there. If you do not have access to the Docker Hub repository, contact [support](https://support.merginmaps.com/new-ticket).

Perform the migration:

1. Upgrade PostgreSQL to version 17.
   - If you are going to upgrade PostgreSQL, make sure you back up your database before proceeding.
    
    ```bash
    # Stop services so they do not handle any traffic
    docker compose stop server celery-beat celery-worker web proxy
    # Dump the existing database
    docker exec merginmaps-db pg_dump -U postgres -Fc postgres > mergin-pg14.dump

    # Stop all services
    docker compose -f docker-compose.yml down

    # Move the data directory to a PostgreSQL 14 backup folder
    mv mergin-db-enterprise mergin-db-enterprise-pg14

    # Change version of db container to Postgres 17 in docker compose file
    #db:
    #    image: postgres:17

    # Start the database container
    docker compose -f docker-compose.yml up -d db
    # Restore your data to the new PostgreSQL 17 database
    docker exec -i merginmaps-db pg_restore -U postgres -d postgres < mergin-pg14.dump
    ```

2. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
   ```
3. Clone or pull the <GitHubRepo id="MerginMaps/server/blob/2026.10.1/" desc="server repository" /> or download the <GitHubRepo id="MerginMaps/server/blob/2026.10.1/deployment" desc="deployment folder" /> and open the `/enterprise` folder.
   ```bash    
    $ cd server/deployment/enterprise
   ```
    

4. Adapt your existing `docker-compose.yml` and `docker-compose.maps.yml` (if your server has maps enabled) files to the new version.

    - Upgrade the image tags of the server-related containers to the latest version tag `2026.10.1` in `docker-compose.yml`.
    - Upgrade the image tags of `qgis` to the `2026.4.0` image tag and `qgis-extractor` to the `2026.4.1` image tag in `docker-compose.maps.yml`.
    - Add new environment variables to the `mergin-qgis` container in `docker-compose.maps.yml`:
    ```bash
    - QGIS_SERVER_SERVICE_URL=http://localhost:5555
    - QGIS_SERVER_API_WFS3_ROOT_PATH=/wfs3
    ```
5. Double-check that the following environment variable is available and filled in the `.prod.env` environment file. If not, add it.
    ```bash
    # Generate a hash string using the following command (or similar):
    # LC_ALL=C tr -dc 'A-Za-z0-9' < /dev/urandom | head -c 32; echo
    # Add the content to the .prod.env file
    SECURITY_UNLOCK_SALT='<YOUR STRONG HASH>'
    ```
6. This version of the server provides audit logs. To enable or disable the collection of audit logs, use the following variable in the `.prod.env` environment file.
    ```bash
    AUDIT_LOGS_ENABLED=True # False to disable
    ```
7. This version of the server supports [caching](../environment/#caching) in a separate Redis database. Double-check that the following environment variable is available and filled in the `.prod.env` environment file. If not, add it.
    ```bash
    REDIS_URL=redis://merginmaps-redis:6379/1
    ```
8.  Double-check that the following maps-related environment variables are available and filled in the `.prod.env` environment file. If not, add them with the proper values.
    ```bash
    # Enable/disable generating OGC API links for projects
    OGC_API_ENABLED=True # False to disable
    # Enable/disable map sharing for projects
    MAPS_SHARING_ENABLED=True # False to disable
    # Support for multiple background map alternatives
    VECTOR_TILES_LIGHT_STYLE_URL=https://tiles.merginmaps.com/styles/light.json
    VECTOR_TILES_DARK_STYLE_URL=https://tiles.merginmaps.com/styles/dark.json
    ```
9.  If you are using any top proxy settings and maps are enabled in your server, pay attention to update your proxy settings to allow embedding of maps by changing the `Content-Security-Policy` header for the `/maps/embed` path. Add the following lines to <GitHubRepo id="MerginMaps/server/blob/master/deployment/common/ssl-proxy.conf" desc="ssl-proxy.conf" />:
    ```bash
    location ^~ /maps/embed/ {
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Host $http_host;
        proxy_redirect off;
        proxy_pass http://app_server;

        proxy_hide_header X-Frame-Options;
        proxy_hide_header Content-Security-Policy;
        add_header Content-Security-Policy "frame-ancestors *;" always;
    }
    ```

    - If you have enabled OGC API with the `OGC_API_ENABLED` variable and want to integrate it with other web clients, allow CORS for the `/v2/ogc` endpoint in your proxy. An example can be found in the related section of <GitHubRepo id="MerginMaps/server/blob/master/deployment/common/ssl-proxy.conf" desc="ssl-proxy.conf" />.

10. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    $ docker compose -f docker-compose.maps.yml up -d # when maps are enabled
    ```
11. This release of the <MainPlatformName /> server removes a redundant database migration. If your database still references it, remove the reference directly from the `alembic_version` table, either with `psql` or in your favourite PostgreSQL client:
    ```bash
    $ docker exec merginmaps-db psql -U postgres -c "DELETE FROM alembic_version WHERE version_num='35af0c8be41e';"
    ```
12. If you do not have `map_overview` table in your database, run the following commands to create it by running commands in postgres container or in any postgres client (PgAdmin, etc.) connected to your database:
    ```bash
    $ docker exec -it merginmaps-db bash
    $ psql -U postgres
    ```

    Run following SQL for creating the `map_overview` table and its indexes:

    ```sql
    BEGIN;

    CREATE SEQUENCE IF NOT EXISTS public.map_overview_id_seq;
    
    CREATE TABLE IF NOT EXISTS public.map_overview
    (
        id              INTEGER           NOT NULL DEFAULT nextval('map_overview_id_seq'::regclass),
        project_id      UUID              NOT NULL,
        version         INTEGER,
        config          JSON,
        error           CHARACTER VARYING,
        data_location   CHARACTER VARYING,
        qgis_file       CHARACTER VARYING,
        created_at      TIMESTAMP WITHOUT TIME ZONE DEFAULT now(),

        CONSTRAINT pk_map_overview
            PRIMARY KEY (id, project_id),

        CONSTRAINT fk_map_overview_project_id_project
            FOREIGN KEY (project_id)
            REFERENCES public.project (id)
            ON DELETE CASCADE,

        CONSTRAINT uq_map_overview_data_location
            UNIQUE (data_location)
    );

    CREATE INDEX IF NOT EXISTS ix_map_overview_project_id
        ON public.map_overview (project_id ASC NULLS LAST);

    CREATE INDEX IF NOT EXISTS ix_map_overview_version
        ON public.map_overview (version ASC NULLS LAST);

    CREATE INDEX IF NOT EXISTS ix_map_overview_created_at
        ON public.map_overview (created_at ASC NULLS LAST);

    COMMIT;
    ```

    If this table is missing, the migrations in the next step will fail.

13. Check that you are on the correct database migration versions (`c40e5e645b57`, `b9ec9ab6694f`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    c40e5e645b57
    b9ec9ab6694f
    ```
    - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp c40e5e645b57
    $ docker exec merginmaps-server flask db stamp b9ec9ab6694f
    ```
14. Run the database migration:

    ```bash
    $ docker exec merginmaps-server flask db upgrade community@head
    $ docker exec merginmaps-server flask db upgrade enterprise@head
    ```

    ::: tip New database schema
    This will create a new database schema `audit`. If the application connects to the database as a different PostgreSQL user (not the owner of the tables), you will need to grant this user `USAGE` on the new schema and `SELECT` on its tables. Do not forget to also grant `EXECUTE` on the functions `ensure_log_partitions(integer)` and `before_insert_log()`.
    :::

## From 2025.5.x to 2025.7.x {#migration-guide-from-2025-5-x-to-2025-7-x}

<MigrationType type="EE" />

Perform the migration:

1. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
   ```
2. Clone or pull the <GitHubRepo id="MerginMaps/server/blob/2025.7.3-ee/" desc="server repository" /> or download <GitHubRepo id="MerginMaps/server/blob/2025.7.3-ee/deployment" desc="deployment folder" /> and open `/enterprise` folder.
   ```bash    
    $ cd server/deployment/enterprise
   ```
3. Adapt your existing `docker-compose.yml` and `docker-compose.maps.yml` file to the new version.
4. If you have installed maps stack, change `qgis_extractor` service image version to 2025.3.0 in `docker-compose.maps.yml`.

:::warning Version breaking change
Previously used image version for service `qgis_extractor` (2025.1.0) is not compatible with latest version of Mergin Maps server.
:::

5. If you have installed maps stack, add new environment variables to `qgis_extractor` service in `docker-compose.maps.yaml`.
  ```yaml
  environment:
      - OVERVIEWS_DATA_DIR=/data
      - MM_WMS_TILE_BUFFER=100
      - MM_WMS_AVOID_ARTIFACTS=1
      - BROKER_URL=redis://mergin-redis:6379/0
      - CELERY_RESULT_BACKEND=redis://mergin-redis:6379/0
  ```

You can also clean the following variables from `.prod.env`:

  ```bash
  QGIS_EXTRACTOR_TIMEOUT
  QGIS_EXTRACTOR_API_URL
  ```

6. Start up your docker containers
   ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    $ docker compose -f docker-compose.maps.yml up -d # or similarly, based on your deployment
   ```
7. Check that you are on correct database migration versions (`6cb54659c1de`, `e95d051969ce`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    6cb54659c1de
    e95d051969ce
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 6cb54659c1de
    $ docker exec merginmaps-server flask db stamp e95d051969ce
    ```

8. If you do not have `map_overview` table in your database, run the following commands to create it by running commands in postgres container or in any postgres client (PgAdmin, etc.) connected to your database:
    ```bash
    $ docker exec -it merginmaps-db bash
    $ psql -U postgres
    ```

    Run following SQL for creating the `map_overview` table and its indexes:

    ```sql
    BEGIN;

    CREATE SEQUENCE IF NOT EXISTS public.map_overview_id_seq;

    CREATE TABLE IF NOT EXISTS public.map_overview
    (
        id              INTEGER           NOT NULL DEFAULT nextval('map_overview_id_seq'::regclass),
        project_id      UUID              NOT NULL,
        version         CHARACTER VARYING,
        config          JSON,
        data_location   CHARACTER VARYING,
        qgis_file       CHARACTER VARYING,

        CONSTRAINT pk_map_overview
            PRIMARY KEY (id, project_id),

        CONSTRAINT fk_map_overview_project_id_project
            FOREIGN KEY (project_id)
            REFERENCES public.project (id)
            ON DELETE CASCADE
    );

    CREATE INDEX IF NOT EXISTS ix_map_overview_project_id
        ON public.map_overview (project_id ASC NULLS LAST);

    CREATE INDEX IF NOT EXISTS ix_map_overview_version
        ON public.map_overview (version ASC NULLS LAST);

    COMMIT;
   ```

If this table is missing, the migrations in the next step will fail.

9. Run the database migration:

    ```bash
    $ docker exec merginmaps-server flask db upgrade community@b9ec9ab6694f
    $ docker exec merginmaps-server flask db upgrade enterprise@c40e5e645b57
    ```

## From 2025.2.x to 2025.7.x (CE) {#migration-guide-from-2025-2-x-to-2025-7-x-ce}

<MigrationType type="CE" />

Perform the migration:

1. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
   ```
2. Clone or pull the <GitHubRepo id="MerginMaps/server/blob/2025.7.3/" desc="server repository" /> or download <GitHubRepo id="MerginMaps/server/blob/2025.7.3/deployment" desc="deployment folder" /> and open `/community` folder.
   ```bash    
    $ cd server/deployment/community
   ```
3. Adapt your existing `docker-compose.yml` and `.prod.env` environment variables to the new version.
4. Upgrade your nginx proxy configuration file with the latest version available in the <GitHubRepo id="MerginMaps/server/blob/master/deployment/common/nginx.conf" desc="nginx.conf" /> (This is a necessary step for improved downloading of zip files from the dashboard).
5. If you want to persist diagnostic logs from a mobile application and QGIS plugin, run the following command to set proper permissions for the folder `/diagnostic_logs` used for storing log files:
   ```bash
   $ sh ../common/set_permissions.sh diagnostic_logs
   ```
You can also disable this persistence in <GitHubRepo id="MerginMaps/server/blob/master/deployment/community/docker-compose.yml" desc="docker-compose.yml" /> `server` service definition.
6. Start up your docker containers
   ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
   ```
7. Check that you are on correct database migration versions (`ba5051218de4`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    35af0c8be41e (head)
    ba5051218de4
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 35af0c8be41e
    $ docker exec merginmaps-server flask db stamp ba5051218de4
    ```
8. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade heads    
    # New head will be community@b9ec9ab6694f
    ```

## From 2025.3.x to 2025.5.x {#migration-guide-from-2025-3-x-to-2025-5-x}

<MigrationType type="EE" />

Perform the migration:

1. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
   ```
2. Please clone or pull the <GitHubRepo id="MerginMaps/server/blob/2025.5.1/" desc="server repository" /> or download <GitHubRepo id="MerginMaps/server/blob/2025.5.1/deployment" desc="deployment folder" />
   ```bash    
    $ cd server/deployment/enterprise
   ```
3. Adapt your existing `docker-compose.yml` file to the new version.
4. Upgrade your nginx proxy configuration file with the latest version available in the <GitHubRepo id="MerginMaps/server/blob/master/deployment/common/nginx.conf" desc="nginx.conf" /> (This is a necessary step for improved downloading of zip files from the dashboard).
5. If you want to persist diagnostic logs from a mobile application and QGIS plugin, run the following command to set proper permissions for the folder `/diagnostic_logs` used for storing log files:
   ```bash
   $ sh ../common/set_permissions.sh diagnostic_logs
   ```
You can also disable this persistence in <GitHubRepo id="MerginMaps/server/blob/master/deployment/enterprise/docker-compose.yml" desc="docker-compose.yml" /> `server` service definition.
6. Start up your docker containers
   ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
   ```
7. Check that you are on correct database migration versions (`5ad13be6f7ef`, `819e6b20ee93`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    5ad13be6f7ef
    819e6b20ee93
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 5ad13be6f7ef
    $ docker exec merginmaps-server flask db stamp 819e6b20ee93
    ```
8. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@6cb54659c1de
    $ docker exec merginmaps-server flask db upgrade enterprise@e95d051969ce
    ```

:::warning Downloading zip files from the dashboard
Zip files are now stored in temporary storage and are deleted after 7 days. This can increase the storage usage of <MainPlatformName /> server. Make sure you have enough space on your server.
:::

### Enable Single Sign-On

To enable Single Sign-On for your server, follow the instructions in [Deployment of Single Sign On](../sso-deployment).

## From 2025.2.x to 2025.3.x {#migration-guide-from-2025-2-x-to-2025-3-x}

<MigrationType type="EE" />

::: tip Changes on deployment behaviour
Release 2025.3.x brings some changes on <MainPlatformName /> docker compose orchestration deployment procedure.
:::

Get the latest <GitHubRepo id="MerginMaps/server/blob/2025.3.2/deployment/enterprise/docker-compose.yml" desc="docker-compose file" />  or update docker images manually to version `2025.3.0`.
Perform the migration:

1. Stop your running docker containers
   ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your previous deployment
    # INFO: After shutdown update the docker-compose.yml file to latest release
   ```
2. Please clone the <GitHubRepo id="MerginMaps/server/blob/2025.3.2/" desc="server repository" /> or download <GitHubRepo id="MerginMaps/server/blob/2025.3.2/deployment/" desc="deployment folder" />
   ```bash    
    $ cd server/deployment/enterprise
   ```
3. If you plan to use the new webmaps stacks, adapt your existing `.prod.env` and `docker-compose.yml` files. Move/copy them to the `enterprise` deployment folder  
   ```bash
    $ cp /some/path/.prod.env . # assuming you are located in `server/deployment/enterprise`
    $ cp /some/path/docker-compose.yml . # assuming you are located in `server/deployment/enterprise`
   ```
4. Start up your docker containers
   ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    $ docker compose -f docker-compose.maps.yml up -d # If you want to deploy webmaps stack
   ```
5. Check that you are on correct versions (`ba5051218de4`, `ba5ae5972c4a`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    ba5051218de4
    ba5ae5972c4a
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp ba5051218de4
    $ docker exec merginmaps-server flask db stamp ba5ae5972c4a
    ```
6. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@5ad13be6f7ef
    $ docker exec merginmaps-server flask db upgrade enterprise@819e6b20ee93
    ```

## From 2024.2.x to 2025.2.x (CE) {#migration-guide-from-2024-2-x-to-2025-2-x-ce}

::: tip Before you upgrade!
Release 2025.2.x brings significant changes on <MainPlatformName /> docker compose orchestration infrastructure.

Previous individual `server` container is replaced by 3 service dedicated containers that split the core components of <MainPlatformName />, `server-gunicorn` the app, `celery-beat` Celery task scheduler and `celery-worker` a dedicated worker container for Celery tasks.

The proxy container now uses a new nginx image, and its default port has changed to 8080.
:::

<MigrationType type="CE" />

Get the latest <GitHubRepo id="MerginMaps/server/blob/2025.2.3/docker-compose.yml" desc="docker-compose file" />  or update docker images manually to version `2025.2.2`.
Perform the migration:

1. Stop your running docker containers
    ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your deployment
    # INFO: After shutdown update the docker-compose.yml file to latest release
    ```

2. Double check if below environment variables are available and filled in `.prod.env` environment file. If not, add them.
    ```bash
    SECURITY_EMAIL_SALT='<YOUR STRONG HASH>'
    SECURITY_BEARER_SALT='<YOUR STRONG HASH>'
    PORT=5000
    ```

3. Start up your docker containers
   - If you stopped the containers during step `1` with new version compose file, you need to manually stop and remove containers.
    ```bash
    $ docker stop merginmaps-db merginmaps-proxy merginmaps-redis merginmaps-server merginmaps-web
    $ docker rm merginmaps-db merginmaps-proxy merginmaps-redis merginmaps-server merginmaps-web
    ```

   - After this you can start the new containers
    ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    ```

4. Check that you are on correct versions (`35af0c8be41e`, `a5d4defded55`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    35af0c8be41e (head)
    a5d4defded55 
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 35af0c8be41e
    $ docker exec merginmaps-server flask db stamp a5d4defded55
    ```

5. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade heads    
    ```

## From 2024.4.x to 2025.2.x {#migration-guide-from-2024-4-x-to-2025-2-x}

::: tip Before you upgrade!
Release 2025.2.x brings significant changes on <MainPlatformName /> docker compose orchestration infrastructure.

Previous individual `server` container is replaced by 3 service dedicated containers that split the core components of <MainPlatformName />, `server-gunicorn` the app, `celery-beat` Celery task scheduler and `celery-worker` a dedicated worker container for Celery tasks.
:::

<MigrationType type="EE" />

Get the <GitHubRepo id="MerginMaps/server/blob/2025.2.3/docker-compose.yml" desc="docker-compose file" />  or update docker images manually to version `2025.2.0`.
Perform the migration:

1. Stop your running docker containers and build the new images
    ```bash
    $ docker compose -f docker-compose.yml down # or similarly, based on your deployment
    # INFO: After shutdown update the docker-compose.yml file to latest release
    ```

2. Double check if below environment variables are available and filled in `.prod.env` environment file. If not, add them.   
    ```bash
    SECURITY_EMAIL_SALT='<YOUR STRONG HASH>'
    SECURITY_BEARER_SALT='<YOUR STRONG HASH>'
    PORT=5000
    ```

3. Start up your docker containers
   - If you stopped the containers during step `1` with new version compose file, you need to manually stop and remove containers.
    ```bash
    $ docker stop merginmaps-db merginmaps-proxy merginmaps-redis merginmaps-server merginmaps-web
    $ docker rm merginmaps-db merginmaps-proxy merginmaps-redis merginmaps-server merginmaps-web
    ```

   - After this you can start the new containers
    ```bash
    $ docker compose -f docker-compose.yml up -d # or similarly, based on your deployment
    ```

4. Check that you are on correct versions (`07f2185e2428`, `df5b4efdae7b`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    07f2185e2428
    df5b4efdae7b
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 07f2185e2428
    $ docker exec merginmaps-server flask db stamp df5b4efdae7b
    ```

5. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@ba5051218de4
    $ docker exec merginmaps-server flask db upgrade enterprise@ba5ae5972c4a
    ```


## From 2024.3.x to 2024.4.x {#migration-guide-from-2024-3-x-to-2024-4-x}

Update docker images in `docker-compose.yml` to version `2024.4.0`.
Perform the migration:

<MigrationType type="EE" />
1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on correct versions (`0e3fc92aeaaa`, `223e3be99e92`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    0e3fc92aeaaa
    223e3be99e92
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 0e3fc92aeaaa
    $ docker exec merginmaps-server flask db stamp 223e3be99e92
    ```

3. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@07f2185e2428
    $ docker exec merginmaps-server flask db upgrade enterprise@df5b4efdae7b
    ```

## From 2024.2.x to 2024.3.x {#migration-guide-from-2024-2-x-to-2024-3-x}

Update docker images in `docker-compose.yml` to version `2024.3.0`.
Perform the migration:

<MigrationType type="EE" />
1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on correct versions (`a5d4defded55`, `223e3be99e92`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    a5d4defded55
    223e3be99e92 (head)
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp a5d4defded55
    $ docker exec merginmaps-server flask db stamp 223e3be99e92
    ```

3. Run the database migration:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@0e3fc92aeaaa
    ```

## From 2023.6.1 to 2024.2.x (CE) {#migration-guide-from-2023-6-1-to-2024-2-x-ce}

Get the <GitHubRepo id="MerginMaps/server/blob/2024.2.2/docker-compose.yml" desc="docker-compose file" />  or update docker images manually.

<MigrationType type="CE" />
Update image to `2024.2.2` and perform the migration:

1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on correct versions (`35af0c8be41e`, `3a77058a2fd7`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    3a77058a2fd7
    35af0c8be41e
    ```

   - If you do not see the version numbers at all, run the following commands:
    ```bash
    $ docker exec merginmaps-server flask db stamp 35af0c8be41e
    $ docker exec merginmaps-server flask db stamp 3a77058a2fd7
    ```

3. Run the database migration, there will be several updates:
    ```bash
    $ docker exec merginmaps-server flask db upgrade heads
    ```

<MigrationType type="EE" />
Update image to `2024.2.1` and perform the migration:

1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on correct versions (`3a77058a2fd7`, `0d867687ab64`).
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    3a77058a2fd7
    0d867687ab64
    ```

   - If you do not see the version numbers at all, run the following command:
    ```bash
    $ docker exec merginmaps-server flask db stamp 3a77058a2fd7
    $ docker exec merginmaps-server flask db stamp 0d867687ab64
    ```

3. Run the database migration, there will be several updates running in each script:
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@a5d4defded55
    $ docker exec merginmaps-server flask db upgrade enterprise@head
    ```

## From 2023.2.0+ to 2023.6.1 {#migration-guide-from-2023-2-0-to-2023-6-1}

⚠️ If you are on a server version lower than `2023.2.0`, it is important to first [upgrade to `2023.2.0`](#migration-guide-from-any-previous-version-to-2023-2-0) before continuing with this migration.

-----

Get the latest <GitHubRepo id="MerginMaps/server/blob/2023.6.1/docker-compose.yml" desc="docker-compose file" />  or update docker images manually to version `2023.6.1`.
Perform the migration:

<MigrationType type="CE" />

1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on a correct version (`b6cb0a98ce20`)
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    b6cb0a98ce20 # <--- important
    ```

   - If you do not see the version number on the last line, run the following command:
    ```bash
    $ docker exec merginmaps-server flask db stamp b6cb0a98ce20
    ```

3. Run the database migration
    ```bash
    $ docker exec merginmaps-server flask db upgrade 3a77058a2fd7
    ```

<MigrationType type="EE" />
1. Start up your docker containers
    ```bash
    $ docker compose -f docker-compose.yml up # or similarly, based on your deployment
    ```

2. Check that you are on correct versions (`b6cb0a98ce20`, `0d867687ab64`)
    ```bash
    $ docker exec merginmaps-server flask db current
    INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
    INFO  [alembic.runtime.migration] Will assume transactional DDL.
    b6cb0a98ce20
    0d867687ab64
    ```

   - If you do not see the version numbers, run the following command:
    ```bash
    $ docker exec merginmaps-server flask db stamp b6cb0a98ce20
    $ docker exec merginmaps-server flask db stamp 0d867687ab64
    ```

3. Run the database migration
    ```bash
    $ docker exec merginmaps-server flask db upgrade community@3a77058a2fd7
    ```

## Any previous version to 2023.2.0 {#migration-guide-from-any-previous-version-to-2023-2-0}

Besides various fixes, enhancements and performance improvements the most notable change recently introduced is the concept of workspaces. For Community Edition it means there is a **common shared workspace (global workspace)** for all users where all projects are stored, instead of having a personal or organisational namespace for projects.

:::tip
In case you do not need your previous data, we advise to start with [clean deployment](../install/) without the need to follow this migration guide.
:::

**Upgrading to 2023.2**

 1. Synchronise **all your projects and devices** using <MobileAppName /> and <QGISPluginName />. Make sure there are no pending changes. 

 2. After synchronisation, all downloaded projects need to be **removed** from all devices using  <MobileAppName /> and <QGISPluginName />

 3. Backup your database ⚠️

```bash
$ docker exec merginmaps-db pg_dump -U postgres -Fc postgres > pg_backup.dump
```

 4. Stop all running <MainPlatformName /> services (from project root folder)
```bash
$ docker compose -f docker-compose.yml stop
```

 5. Pull the latest changes
```bash
$ git pull
```

 6. Set environment variables `.prod.env`. **Important** ⚠️

<MigrationType type="CE" />

As mentioned earlier, <CommunityPlatformName /> operates with one global workspace. We will set it up now.
Specify its name with the following environment variable:

 - `GLOBAL_WORKSPACE=ShinyWorkspace` - name of your workspace. A good fit is the name of your company or team. This value *should not be changed* later.

:::tip
You can find all available environment variables [here](../environment/) together with a tutorial on how to set them up.
:::

Further, you need to set a default role for people in your workspace *(learn more about our [permissions and roles system here](../../manage/permissions/))*. 
**Pick one** of these options :
 - `GLOBAL_READ=0` everyone will have guest role (without access to any project unless explicitly granted)
 - `GLOBAL_READ=1` everyone will have reader role (they can read/download all projects in the workspace)
 - `GLOBAL_WRITE=1` everyone will have writer role (they can contribute to all projects in the workspace, e.g. upload files)
 - `GLOBAL_ADMIN=1` everyone will have admin role (they can create new projects and share projects with others)

You can specify the maximum storage for your shiny new workspace 🌟 with the following variable:

 - `GLOBAL_STORAGE=10737418240` - workspace storage in bytes (10 GB in the example)

:::tip
New users can be created from <MainPlatformName /> administration panel, by navigating to `<your_url>/admin`.
:::

<MigrationType type="EE" />
There are few settings you may want to change values for:

 - `WORKSPACE_STORAGE_SIZE=104857600` - workspace storage in bytes (100 MB in the example)
 - `WORKSPACE_INVITATION_EXPIRATION=7` - days for valid invitation to expire
 - `WORKSPACE_EXPIRATION=7` - days for deleted workspace to be cleaned up
 - `USER_WORKSPACES_ALLOWED=1` - whether users can create their own workspaces
 - `USER_SELF_REGISTRATION=1` - whether users can register themselves, if set to 0, new users can be only added by admin


7. Make sure projects volume mounts in `docker-compose` file still match (You can set up new volumes by following the [quick start guide](../install/)). Switch to new server version and PostgreSQL to at least version 12 (14 recommended) by running new docker containers:
```bash
$ docker compose -f docker-compose.yml up
```

8. Restore backup from older PostgreSQL version, e.g.:

```bash
$ docker cp pg_backup.dump merginmaps-db:/tmp
$ docker exec -it merginmaps-db bash
root@merginmaps-db$ pg_restore -U postgres -Fc -d postgres < /tmp/pg_backup.dump 
```

*You might see some warnings about using public schema, you can safely ignore those.*

:::warning
If your PostgreSQL settings were custom, you might need to follow official instructions for upgrading the PostgreSQL cluster.
:::

### Database migration

<MigrationType type="CE" />

In this step we will select a global workspace (e.g. my-company) where all your projects will be merged. Your projects are migrated as follows: former namespace is prepended to project name and whole project is moved to new global workspace, for example:

	john.doe/survey -> my-company/john.doe_survey
    my-org/projectA -> my-company/my-org_projectA

Run DB migration scripts in `merginmaps-server` container:

```bash
$ docker exec -it merginmaps-server bash

# stamp database to state of release 2021.6.1, 
# if there is existing alembic record you might need to patch it manually 
$ flask db stamp 2686074eff45 # ← state of 2021.6.1
$ flask db upgrade dbd428cda965 # sync with pre-2023 releases
$ flask db upgrade 0ab6a1fbf974

$ echo $GLOBAL_WORKSPACE # make sure the GLOBAL_WORKSPACE variable is set and has the desired value

$ flask db upgrade 35af0c8be41e
$ flask db upgrade 1fcbea2a0f2c
$ flask db upgrade 3daefa84ce67
$ flask db upgrade b6cb0a98ce20
```

If all goes well your database should end up in the following state

```bash
$ flask db current
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
b6cb0a98ce20 (head)
35af0c8be41e (head)
```

<MigrationType type="EE" />
In this step all your user and organisation namespaces will be migrated to workspaces keeping their original names. From now on there won't be any difference between user and organisation namespace.

Run DB migration scripts in `merginmaps-server` container:

```bash
$ docker exec -it merginmaps-server bash

# stamp database to state of release 2021.6.1, 
# if there is existing alembic record you might need to patch it manually 
$ flask db stamp 2686074eff45 # ← state of 2021.6.1
$ flask db stamp f2f038cbae06 # ← state of 2021.6.1 (enterprise branch)
$ flask db upgrade community@dbd428cda965  # sync with pre-2023 releases

# run bunch of workspace related updates
$ flask db upgrade community@0ab6a1fbf974 
$ flask db upgrade enterprise@92a63acb7973
$ flask db upgrade community@1fcbea2a0f2c
$ flask db upgrade community@3daefa84ce67
$ flask db upgrade community@b6cb0a98ce20
$ flask db upgrade enterprise@0d867687ab64
```

If all goes well your database should end up in the following state

```bash
$ flask db current
INFO  [alembic.runtime.migration] Context impl PostgresqlImpl.
INFO  [alembic.runtime.migration] Will assume transactional DDL.
0d867687ab64 (head)
b6cb0a98ce20 (head)
```


Your should be successfully migrated. Please note that files on your disk were not touched, only project names (namespaces) were changed.

You can now download and continue working with your projects.
