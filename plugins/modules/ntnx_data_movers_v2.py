#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_data_movers_v2
short_description: Create or delete data movers in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create or delete a data mover in Nutanix Prism Central.
    - A data mover represents an external backup or restore agent.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Data Mover) -
      Required Roles: Backup Admin, Prism Admin, Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - >-
      B(Delete a Data Mover) -
      Required Roles: Backup Admin, Prism Admin, Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
    state:
        description:
            - If C(state) is C(present), the module will create a data mover.
            - If C(state) is C(absent), the module will delete the data mover with the given external ID.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The External ID of the data mover.
            - Required for deleting a data mover.
        type: str
    name:
        description:
            - Client-supplied label for the data mover.
            - Required for creating a data mover.
        type: str
    description:
        description:
            - Free-form description of the data mover, typically used by the backup vendor to record the originating job or workflow.
        type: str
    preferred_protocol:
        description:
            - Protocol that the data mover uses on the data plane. Currently only gRPC is supported.
        type: str
        choices:
            - GRPC
    project_ext_id:
        description:
            - External identifier of the project that owns the data mover.
            - Set by the server at creation time.
            - Tenants see only data movers that belong to their project.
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
- name: Create a data mover
  nutanix.ncp.ntnx_data_movers_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "data_mover_ansible"
    description: "Data mover created by Ansible"
    preferred_protocol: "GRPC"
    project_ext_id: "00000000-0000-0000-0000-000000000000"
  register: result
  ignore_errors: true

- name: Delete a data mover
  nutanix.ncp.ntnx_data_movers_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating or deleting a data mover.
        - If C(wait) is true and the operation is Create, it will contain the data mover details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "description": "Data mover created by Ansible",
            "ext_id": "773a3f5c-1447-42d4-7664-0668d2991f95",
            "links": null,
            "name": "data_mover_ansible",
            "owner_ext_id": "00000000-0000-0000-0000-000000000000",
            "preferred_protocol": "GRPC",
            "project_ext_id": "00000000-0000-0000-0000-000000000000",
            "tenant_id": null
        }

task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:6cf3e77b-a5bf-5b9c-bd8a-52b408c73c00"

ext_id:
    description:
        - The external ID of the data mover.
    returned: always
    type: str
    sample: "773a3f5c-1447-42d4-7664-0668d2991f95"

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
    returned: When there is an error or in check mode operation
    type: str
    sample: "Data mover with ext_id:7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0 will be deleted."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_data_mover_api_instance,
    get_etag,
)
from ..module_utils.v4.data_protection.helpers import get_data_mover  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_ext_id_from_task_completion_details,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_dataprotection_py_client as data_protection_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as data_protection_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        project_ext_id=dict(type="str"),
        description=dict(type="str"),
        preferred_protocol=dict(
            type="str",
            choices=["GRPC"],
            obj=data_protection_sdk.DataMoverProtocol,
        ),
    )
    return module_args


def create_data_mover(module, result, api_instance):
    validate_required_params(module, ["name"])
    sg = SpecGenerator(module)
    default_spec = data_protection_sdk.DataMover()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating create data mover spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_data_mover(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating data mover",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_ext_id_from_task_completion_details(
            task_status,
            name=TASK_CONSTANTS.CompletetionDetailsName.DATA_MOVER,
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_data_mover(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for data mover"
                ),
                msg="Failed to get entity ext_id from task for data mover",
            )
    result["changed"] = True


def delete_data_mover(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Data mover with ext_id:{0} will be deleted.".format(ext_id)
        return

    current_spec = get_data_mover(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting data mover", **result
        )
    kwargs = {"if_match": etag}

    resp = None
    try:
        resp = api_instance.delete_data_mover_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting data mover",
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
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("name",)),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_dataprotection_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_data_mover_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        create_data_mover(module, result, api_instance)
    else:
        delete_data_mover(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
