#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_files_resume_replication_v2
short_description: Resume data replication for Nutanix Files
version_added: "2.7.0"
description:
    - Resume data replication for Nutanix Files replication policies.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Perform resume replication) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will resume the data replication.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    replication_direction:
        description:
            - Post failover, when both primary and secondary file servers are active, use this configuration to select
              resume replication from primary or secondary file server.
        type: str
        choices:
            - PRIMARY_TO_SECONDARY
            - SECONDARY_TO_PRIMARY
    primary_file_server_ext_id:
        description:
            - The External ID of the primary file server for the replication.
        type: str
        required: true
    secondary_file_server_ext_id:
        description:
            - The External ID of the secondary file server for the replication.
        type: str
    primary_cluster_ext_id:
        description:
            - Cluster (ex. Prism element) External ID where the primary file server of the replication configuration
              is registered.
            - This is a required field in case of C(METRO) policy.
        type: str
    secondary_cluster_ext_id:
        description:
            - Cluster (ex. Prism element) External ID where the secondary file server of the replication configuration
              is registered.
            - This is a required field in case of C(METRO) policy.
        type: str
    active_directory:
        description:
            - File server's active directory server configuration.
        type: dict
        suboptions:
            credential:
                description:
                    - Credentials to access primary active directory of the file server.
                type: dict
                required: true
                suboptions:
                    username:
                        description:
                            - Name of the user.
                        type: str
                    password:
                        description:
                            - Password of the user.
                        type: str
            preferred_domain_controller:
                description:
                    - Use a specific domain controller for the join-domain operation in a multi-DC active directory setup.
                    - The preferred domain controller cannot be an IP address. It has to be FQDN.
                type: str
    dns:
        description:
            - Primary DNS configuration of the file server.
        type: dict
        suboptions:
            preferred_name_server:
                description:
                    - Preferred name server for a file server.
                type: str
            action:
                description:
                    - Displays the DNS action type. This is applicable to revise DNS API only.
                type: str
                choices:
                    - ADD
                    - REMOVE
            credential:
                description:
                    - User credential.
                type: dict
                suboptions:
                    username:
                        description:
                            - Name of the user.
                        type: str
                    password:
                        description:
                            - Password of the user.
                        type: str
    type:
        description:
            - Type of the failover.
        type: str
        choices:
            - PLANNED
            - UNPLANNED
            - FAILBACK
    replication_policy_ext_ids:
        description:
            - List of External IDs of the replication policies to be used for failover.
        type: list
        elements: str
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
- name: Resume replication from primary to secondary
  nutanix.ncp.ntnx_files_resume_replication_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    primary_file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
    secondary_file_server_ext_id: "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6"
    replication_direction: PRIMARY_TO_SECONDARY
    replication_policy_ext_ids:
      - "63311404-8b2e-4dbf-9e33-7848cc88d330"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for the resume replication action.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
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
    returned: When there is an error
    type: str
    sample: "Api Exception raised while performing resume replication"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_replication_policies_api_instance,
)
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_files_py_client as files_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as files_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    credential_spec = dict(
        username=dict(type="str"),
        password=dict(type="str", no_log=True),
    )

    active_directory_spec = dict(
        credential=dict(
            type="dict",
            options=credential_spec,
            required=True,
            obj=files_sdk.Credential,
            no_log=False,
        ),
        preferred_domain_controller=dict(type="str"),
    )

    dns_spec = dict(
        preferred_name_server=dict(type="str"),
        action=dict(
            type="str",
            choices=["ADD", "REMOVE"],
            obj=files_sdk.DnsActionType,
        ),
        credential=dict(
            type="dict",
            options=credential_spec,
            obj=files_sdk.Credential,
            no_log=False,
        ),
    )

    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        replication_direction=dict(
            type="str",
            choices=["PRIMARY_TO_SECONDARY", "SECONDARY_TO_PRIMARY"],
            obj=files_sdk.ReplicationDirection,
        ),
        primary_file_server_ext_id=dict(type="str", required=True),
        secondary_file_server_ext_id=dict(type="str"),
        primary_cluster_ext_id=dict(type="str"),
        secondary_cluster_ext_id=dict(type="str"),
        active_directory=dict(
            type="dict",
            options=active_directory_spec,
            obj=files_sdk.ADServerSpec,
        ),
        dns=dict(type="dict", options=dns_spec, obj=files_sdk.DnsRecordSpec),
        type=dict(
            type="str",
            choices=["PLANNED", "UNPLANNED", "FAILBACK"],
            obj=files_sdk.FailoverType,
        ),
        replication_policy_ext_ids=dict(type="list", elements="str"),
    )
    return module_args


def resume_replication(module, result, api_instance):
    validate_required_params(module, ["primary_file_server_ext_id"])
    sg = SpecGenerator(module)
    default_spec = files_sdk.ResumeReplicationSpec()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating resume replication spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.resume_replication(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while performing resume replication",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_replication_policies_api_instance(module)
    resume_replication(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
