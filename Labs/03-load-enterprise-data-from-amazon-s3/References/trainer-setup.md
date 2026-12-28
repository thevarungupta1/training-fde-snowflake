# Lab 03 trainer preparation

Complete this setup before class. Learners should not receive AWS keys or administrator roles.

1. Use an approved private S3 bucket. Create a dedicated prefix such as `cbre/class01/`. Upload [tenants.csv](tenants.csv), [leases.csv](leases.csv), and [payments.csv](payments.csv) directly under that prefix. Keep the original names and headers.
2. Have the AWS administrator provision a role for the class prefix. Allow bucket location and prefix-scoped listing on the bucket, and object reads for this prefix. If you use a customer-managed KMS key, confirm decryption access. Never distribute keys to learners.
3. Use the [Snowflake S3 integration procedure](https://docs.snowflake.com/en/user-guide/data-load-s3-config-storage-integration) for IAM policy and trust setup. In a dedicated sandbox, an authorized administrator can adapt the following template. Replace both example values and use the same trailing slash throughout. If a resource already exists, review it with its owner before proceeding.

```sql
CREATE STORAGE INTEGRATION CBRE_CLASS_S3
 TYPE = EXTERNAL_STAGE STORAGE_PROVIDER = 'S3' ENABLED = TRUE
 STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::123456789012:role/REPLACE_ME'
 STORAGE_ALLOWED_LOCATIONS = ('s3://replace-me/cbre/class01/');
DESC INTEGRATION CBRE_CLASS_S3;
```

4. Configure the role trust relationship with `STORAGE_AWS_IAM_USER_ARN` as principal and `STORAGE_AWS_EXTERNAL_ID` as the external ID condition from `DESC`. Wait for propagation. As the authorized stage owner with access to the integration, run the following.

```sql
CREATE SCHEMA IF NOT EXISTS CBRE_TRAINING_DB.SHARED;
CREATE STAGE CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE
 URL='s3://replace-me/cbre/class01/' STORAGE_INTEGRATION=CBRE_CLASS_S3;
GRANT USAGE ON SCHEMA CBRE_TRAINING_DB.SHARED TO ROLE CBRE_L01;
GRANT USAGE ON STAGE CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE TO ROLE CBRE_L01;
LIST @CBRE_TRAINING_DB.SHARED.CBRE_S3_STAGE;
```

5. Repeat the two grants for each learner role that already has database `USAGE`. Test `LIST` and an actual load using a learner role. Run a rehearsal before class. If the S3 stage is unavailable, tell learners to use the internal-stage fallback in the lab manual and mark the result as a simulation. After class, remove only dedicated grants, files, and integration resources in accordance with sandbox policy.
