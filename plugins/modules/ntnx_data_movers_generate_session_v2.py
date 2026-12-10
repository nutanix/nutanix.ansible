#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_data_movers_generate_session_v2
short_description: Generate a data session for a data mover in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Generate a short-lived data-plane session for a data mover to read or write disk data.
    - A recovery-point reference supports only read. A volume-group reference supports both read/write.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Generate a Data Session) -
      Required Roles: Backup Admin, Prism Admin, Project Admin, Project Manager, Super Admin, Tenant Admin, Tenant Consumer
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will generate a data session.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    ext_id:
        description:
            - The External ID of the data mover.
        type: str
        required: true
    operation_type:
        description:
            - Access type requested for the data session.
            - Supported values are READ and WRITE
        type: str
        choices:
            - READ
            - WRITE
        required: true
    spec:
        description:
            - Source for read access or target for write access.
            - Use a volume group or VM disk recovery-point reference for read, and a volume-group disk reference for read/write.
            - Exactly one of the suboptions must be provided.
        type: dict
        required: true
        suboptions:
            volume_group_disk_recovery_point_reference:
                description:
                    - Specifications containing volume group disk recovery point information used to discover the cluster.
                type: dict
                suboptions:
                    volume_group_recovery_point_ext_id:
                        description:
                            - The External ID used to retrieve the volume group recovery point using its URL.
                            - This attribute will be removed in future releases; therefore, use the volume group recovery point external identifier instead.
                        type: str
                        required: true
                    recovery_point_ext_id:
                        description:
                            - The External ID that can be used to retrieve the recovery point using its URL.
                        type: str
                        required: true
                    disk_recovery_point_ext_id:
                        description:
                            - Disk recovery point External ID.
                        type: str
                        required: true
            vm_disk_recovery_point_reference:
                description:
                    - Reference to the disk recovery point that is a part of a VM recovery point.
                type: dict
                suboptions:
                    vm_recovery_point_ext_id:
                        description:
                            - External ID of the VM recovery point.
                        type: str
                        required: true
                    recovery_point_ext_id:
                        description:
                            - The External ID that can be used to retrieve the recovery point using its URL.
                        type: str
                        required: true
                    disk_recovery_point_ext_id:
                        description:
                            - Disk recovery point External ID.
                        type: str
                        required: true
            volume_group_disk_reference:
                description:
                    - Specifications containing volume group disk information used to generate read/write session.
                type: dict
                suboptions:
                    volume_group_ext_id:
                        description:
                            - External ID of the volume group.
                        type: str
                        required: true
                    disk_ext_id:
                        description:
                            - External ID of the volume group disk.
                        type: str
                        required: true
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
- name: Generate a read data session from a VM disk recovery point
  nutanix.ncp.ntnx_data_movers_generate_session_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
    operation_type: "READ"
    spec:
      vm_disk_recovery_point_reference:
        vm_recovery_point_ext_id: "2a114c0e-9431-49ec-85ef-9f5b0047ab8c"
        recovery_point_ext_id: "8f16775e-218d-4535-a278-3e1ea899e8d6"
        disk_recovery_point_ext_id: "6f1c01bd-4833-4101-80bd-04e1af60d0f4"
  register: result
  ignore_errors: true

- name: Generate a write data session to a volume group disk
  nutanix.ncp.ntnx_data_movers_generate_session_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"
    operation_type: "WRITE"
    spec:
      volume_group_disk_reference:
        volume_group_ext_id: "5e2867e1-e7db-4d35-8cbb-d6cc32acb208"
        disk_ext_id: "ff207e17-dc6d-4a21-8ab5-628567c10c74"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for generating a data session.
        - It contains the generated data session details, including the data-plane endpoint and a single-use credential.
    returned: always
    type: dict
    sample:
        {
            "auth_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9",
            "endpoint": {
                "ip_address": {
                    "ipv4": {
                        "prefix_length": 32,
                        "value": "10.96.168.87"
                    },
                    "ipv6": null
                },
                "port": 14231
            },
            "expiry_time": "2027-09-23T14:30:00+00:00",
            "operation_type": "READ",
            "protocol": "GRPC",
            "uri": "grpcs://10.96.168.87:14231"
        }

ext_id:
    description:
        - The External ID of the data mover for which the data session was generated.
    returned: always
    type: str
    sample: "7c6bc5f3-c18c-4702-4c2d-b769fd5f94b0"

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
    sample: "Api Exception raised while generating data session"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_data_mover_api_instance,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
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
    volume_group_disk_recovery_point_reference_spec = dict(
        volume_group_recovery_point_ext_id=dict(type="str", required=True),
        recovery_point_ext_id=dict(type="str", required=True),
        disk_recovery_point_ext_id=dict(type="str", required=True),
    )
    vm_disk_recovery_point_reference_spec = dict(
        vm_recovery_point_ext_id=dict(type="str", required=True),
        recovery_point_ext_id=dict(type="str", required=True),
        disk_recovery_point_ext_id=dict(type="str", required=True),
    )
    volume_group_disk_reference_spec = dict(
        volume_group_ext_id=dict(type="str", required=True),
        disk_ext_id=dict(type="str", required=True),
    )
    spec_spec = dict(
        volume_group_disk_recovery_point_reference=dict(
            type="dict",
            options=volume_group_disk_recovery_point_reference_spec,
        ),
        vm_disk_recovery_point_reference=dict(
            type="dict",
            options=vm_disk_recovery_point_reference_spec,
        ),
        volume_group_disk_reference=dict(
            type="dict",
            options=volume_group_disk_reference_spec,
        ),
    )
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        ext_id=dict(type="str", required=True),
        operation_type=dict(
            type="str",
            choices=["READ", "WRITE"],
            required=True,
            obj=data_protection_sdk.DataMoverOperationType,
        ),
        spec=dict(
            type="dict",
            required=True,
            options=spec_spec,
            obj={
                "volume_group_disk_recovery_point_reference": data_protection_sdk.VolumeGroupDiskRecoveryPointReference,
                "vm_disk_recovery_point_reference": data_protection_sdk.VmDiskRecoveryPointReference,
                "volume_group_disk_reference": data_protection_sdk.VolumeGroupDiskReference,
            },
            mutually_exclusive=[
                (
                    "volume_group_disk_recovery_point_reference",
                    "vm_disk_recovery_point_reference",
                    "volume_group_disk_reference",
                ),
            ],
            required_one_of=[
                (
                    "volume_group_disk_recovery_point_reference",
                    "vm_disk_recovery_point_reference",
                    "volume_group_disk_reference",
                ),
            ],
        ),
    )
    return module_args


def generate_session(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    sg = SpecGenerator(module)
    default_spec = data_protection_sdk.DataSessionSpec()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating data session spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.generate_session(extId=ext_id, body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while generating data session",
        )
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_dataprotection_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_data_mover_api_instance(module)
    generate_session(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
