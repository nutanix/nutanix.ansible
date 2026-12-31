#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_files_vdi_user_sessions_v2
short_description: Update VDI synchronization owner file server for a Nutanix Files user
version_added: "2.7.0"
description:
    - Update the VDI synchronization owner file server for the specified user to resolve conflicted situations.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Update a VDI synchronization user session) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will update the VDI synchronization owner file server for the user.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    file_server_ext_id:
        description:
            - The External ID of the file server.
        type: str
        required: true
    replication_policy_ext_id:
        description:
            - The External ID of the VDI sync replication policy.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the VDI synchronization user session.
        type: str
        required: true
    owner_file_server_ext_id:
        description:
            - File server External ID that is or will become the owner file server for the specified users depending
              on the action performed.
        type: str
        required: true
    wait:
        description:
            - Wait for the task to complete.
        type: bool
        default: true
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_operations_v2
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Update VDI synchronization owner file server for a user
  nutanix.ncp.ntnx_files_vdi_user_sessions_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    replication_policy_ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
    owner_file_server_ext_id: "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for updating the VDI synchronization user session.
        - If C(wait) is true, it will contain the VDI synchronization user session details.
        - If C(wait) is false, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0",
            "owner_file_server_ext_id": "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6",
            "user_name": "example-domain\\example-user"
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the VDI synchronization user session.
    returned: always
    type: str
    sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
skipped:
    description: This indicates whether the task was skipped
    returned: when module is idempotent
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str
failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error, module is idempotent or check mode
    type: str
    sample: "Nothing to change."
"""

import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_replication_policies_api_instance,
)
from ..module_utils.v4.files.helpers import get_vdi_user_session  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        file_server_ext_id=dict(type="str", required=True),
        replication_policy_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
        owner_file_server_ext_id=dict(type="str", required=True),
    )
    return module_args


def check_vdi_user_session_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_vdi_user_session(module, result, api_instance):
    file_server_ext_id = module.params.get("file_server_ext_id")
    replication_policy_ext_id = module.params.get("replication_policy_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    current_spec = get_vdi_user_session(
        module,
        api_instance,
        file_server_ext_id,
        replication_policy_ext_id,
        ext_id,
    )
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating VDI user session", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating update VDI user session spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_vdi_user_session_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_vdi_user_session_by_id(
            fileServerExtId=file_server_ext_id,
            replicationPolicyExtId=replication_policy_ext_id,
            extId=ext_id,
            body=update_spec,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating VDI user session",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_vdi_user_session(
            module,
            api_instance,
            file_server_ext_id,
            replication_policy_ext_id,
            ext_id,
        )
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_replication_policies_api_instance(module)
    update_vdi_user_session(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
