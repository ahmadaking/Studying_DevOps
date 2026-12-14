## Development Lab Rebuild

### Why a Separate Development Environment?

The original IAM Users and Groups lab was initially implemented in the AWS Management Account.

During the development of subsequent IAM labs, a separate AWS Development Account was introduced to provide an isolated environment for hands-on experimentation.

The IAM Users and Groups lab was subsequently recreated in this account.

### Environment Details

|   |   |
| - | - |
|   |   |
|   |   |
|   |   |
|   |   |
|   |   |

### Important Notes

- The original Management Account implementation is retained as historical lab work.
- The Development Account implementation is maintained separately under `dev-lab/01-iam-users-groups/`.
- Subsequent IAM labs use the Development Account implementation where applicable.
- The two environments have separate Terraform configurations and state files.

This separation helps avoid using the AWS Management Account for routine experimentation and provides a dedicated environment for testing IAM permissions and authorization behavior.
