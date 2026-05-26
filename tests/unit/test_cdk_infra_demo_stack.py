import aws_cdk as core
import aws_cdk.assertions as assertions

from cdk_infra_demo.cdk_infra_demo_stack import CdkInfraDemoStack

# example tests. To run these tests, uncomment this file along with the example
# resource in cdk_infra_demo/cdk_infra_demo_stack.py
def test_sqs_queue_created():
    app = core.App()
    stack = CdkInfraDemoStack(app, "cdk-infra-demo")
    template = assertions.Template.from_stack(stack)

#     template.has_resource_properties("AWS::SQS::Queue", {
#         "VisibilityTimeout": 300
#     })
