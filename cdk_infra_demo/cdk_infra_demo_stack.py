from aws_cdk import (
    Stack,
    Duration,
    RemovalPolicy,
    CfnOutput,
    aws_s3 as s3,
    aws_cloudwatch as cw,
)
from constructs import Construct

class CdkInfraDemoStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        # L2 Construct: S3 Bucket with versioning and lifecycle
        bucket = s3.Bucket(self, 'DemoBucket',
            versioned=True,
            encryption=s3.BucketEncryption.S3_MANAGED,
            block_public_access=s3.BlockPublicAccess.BLOCK_ALL,
            removal_policy=RemovalPolicy.DESTROY,
            auto_delete_objects=True,
            lifecycle_rules=[s3.LifecycleRule(
                id='ExpireOldVersions',
                noncurrent_version_expiration=Duration.days(30),
                abort_incomplete_multipart_upload_after=Duration.days(7),
            )],
        )

        # CloudWatch Alarm: alert if more than 100 objects in bucket
        object_count_metric = cw.Metric(
            namespace='AWS/S3',
            metric_name='NumberOfObjects',
            dimensions_map={
                'BucketName': bucket.bucket_name,
                'StorageType': 'AllStorageTypes',
            },
            period=Duration.days(1),
            statistic='Average',
        )

        alarm = cw.Alarm(self, 'BucketObjectCountAlarm',
            metric=object_count_metric,
            threshold=200,
            evaluation_periods=1,
            alarm_description='Alarm when bucket has more than 100 objects',
        )

        CfnOutput(self, 'BucketName', value=bucket.bucket_name)