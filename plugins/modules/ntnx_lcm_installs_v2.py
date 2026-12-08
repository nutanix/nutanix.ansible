#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_lcm_installs_v2
short_description: Perform an install operation on one or more LCM entities
version_added: "2.7.0"
description:
    - Perform an install operation on one or more LCM entities on the target cluster
      identified by the cluster external ID.
    - Each entry in C(entity_install_spec) pairs the external ID of an installable
      entity with the version to install on that entity.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Perform an install operation on one or more LCM entities.) -
      Required Roles: Cluster Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=life_cycle_management&version=v4.5#tag/Installs/operation/performInstall)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will perform the install operation.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    entity_install_spec:
        description:
            - List of entities to install on the cluster identified by C(cluster_ext_id).
            - Each entry pairs the external ID of an installable entity with the version to install.
            - To install on multiple clusters, invoke this module once per cluster with the corresponding C(cluster_ext_id).
        type: list
        elements: dict
        required: true
        suboptions:
            entity_uuid:
                description:
                    - External ID of the LCM entity.
                type: str
                required: true
            install_version:
                description:
                    - The version to install on the entity.
                    - Must match one of the available versions listed for the entity.
                type: str
                required: true
    max_wait_time_in_secs:
        description:
            - Maximum number of seconds LCM waits for VMs to come up after a host exits
              maintenance mode following an upgrade.
        type: int
    cluster_ext_id:
        description:
            - The external ID of the cluster on which the resource is present or the
              operation is being performed.
        type: str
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
- name: Perform an install operation on an LCM entity
  nutanix.ncp.ntnx_lcm_installs_v2:
    nutanix_host: <pc_ip>
    nutanix_username: <user>
    nutanix_password: <pass>
    cluster_ext_id: "00062e00-87eb-ef15-0000-00000000b71a"
    entity_install_spec:
      - entity_uuid: "3c196eac-e1d5-4c8a-9b01-c133f6907ca2"
        install_version: "5.0.0"
  register: result

- name: Perform an install operation with max wait time
  nutanix.ncp.ntnx_lcm_installs_v2:
    nutanix_host: <pc_ip>
    nutanix_username: <user>
    nutanix_password: <pass>
    cluster_ext_id: "00062e00-87eb-ef15-0000-00000000b71a"
    entity_install_spec:
      - entity_uuid: "3c196eac-e1d5-4c8a-9b01-c133f6907ca2"
        install_version: "5.0.0"
    max_wait_time_in_secs: 3600
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for performing the install operation.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    type: dict
    returned: always
    sample:
        {
            "cluster_ext_ids": null,
            "completed_time": "2027-02-16T10:18:32.774591+00:00",
            "completion_details": null,
            "created_time": "2027-02-16T10:12:34.300712+00:00",
            "entities_affected": [
                {
                    "ext_id": "cb954fbf-95df-4603-beaf-2e5fd2309fd6",
                    "name": "PC_10.98.0.146",
                    "rel": "clustermgmt:config:cluster"
                }
            ],
            "error_messages": null,
            "ext_id": "ZXJnb24=:dde3c19f-3c2a-5517-b54a-0495fa17cd8c",
            "is_background_task": false,
            "is_cancelable": false,
            "last_updated_time": "2027-02-16T10:18:32.774590+00:00",
            "legacy_error_message": null,
            "number_of_entities_affected": 1,
            "number_of_subtasks": 1,
            "operation": "PerformInstall",
            "operation_description": "Perform Install",
            "owned_by": null,
            "parent_task": null,
            "progress_percentage": 100,
            "root_task": null,
            "started_time": "2027-02-16T10:12:34.300712+00:00",
            "status": "SUCCEEDED",
            "sub_tasks": [
                {
                    "ext_id": "ZXJnb24=:39f6007c-55f7-4392-52d5-7414ba955a0f",
                    "href": "https://10.98.0.144:9440/api/prism/v4.5/config/tasks/ZXJnb24=:39f6007c-55f7-4392-52d5-7414ba955a0f",
                    "rel": "subtask"
                }
            ],
            "warnings": null
        }
task_ext_id:
    description: The external ID of the task.
    type: str
    returned: always
    sample: "ZXJnb24=:f2efc360-5377-42d3-8e69-f5e3cd7d8f83"
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while performing the install operation"
error:
    description: This field typically holds information about if the task have errors that occurred during the task execution
    returned: When an error occurs
    type: str
    sample: "Failed generating the install spec"
failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.lcm.api_client import get_install_api_instance  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

SDK_IMP_ERROR = None
try:
    import ntnx_lifecycle_py_client as lifecycle_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as lifecycle_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    entity_install_spec = dict(
        entity_uuid=dict(type="str", required=True),
        install_version=dict(type="str", required=True),
    )

    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        entity_install_spec=dict(
            type="list",
            elements="dict",
            options=entity_install_spec,
            required=True,
            obj=lifecycle_sdk.EntityInstallSpec,
        ),
        max_wait_time_in_secs=dict(type="int"),
        cluster_ext_id=dict(type="str"),
    )

    return module_args


def perform_install(module, api_instance, result):
    cluster_ext_id = module.params.get("cluster_ext_id")
    sg = SpecGenerator(module)
    default_spec = lifecycle_sdk.InstallSpec()
    spec, err = sg.generate_spec(obj=default_spec)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating the install spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.perform_install(X_Cluster_Id=cluster_ext_id, body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while performing the install operation",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())

    result["changed"] = True


def run_module():

    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_lifecycle_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "response": None,
        "task_ext_id": None,
    }

    api_instance = get_install_api_instance(module)

    perform_install(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
