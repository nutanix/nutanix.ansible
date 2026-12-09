#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_flow_controller_config_v2
short_description: Update the Flow Controller configuration
version_added: "2.7.0"
description:
    - Update the Flow Controller singleton configuration and recompute the required resources.
    - The operation is asynchronous and validates the requested capabilities and scale.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Update Flow Controller Config) -
      Required Roles: Flow Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=networking)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will update the Flow Controller configuration.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    vm_count:
        description:
            - Total number of VMs to be managed by the Flow Controller.
        type: int
        required: false
    subnet_count:
        description:
            - Total number of subnets to be managed by the Flow Controller.
        type: int
        required: false
    project_ext_id:
        description:
            - External ID of the project that owns this entity.
        type: str
        required: false
    capabilities:
        description:
            - Capabilities and scale parameters configured for the Flow Controller.
        type: dict
        required: false
        suboptions:
            vlan_networking:
                description:
                    - VLAN networking capability for the Flow Controller.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the VLAN networking capability is enabled for the Flow Controller.
                            - Defaults to true.
                        type: bool
            virtual_networking:
                description:
                    - Virtual networking capability for the Flow Controller.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the virtual networking capability is enabled for the Flow Controller.
                        type: bool
                    scale:
                        description:
                            - Scale parameters for the virtual networking capability.
                        type: dict
                        suboptions:
                            vpc_count:
                                description:
                                    - Number of VPCs supported by the Flow Controller.
                                type: int
            network_security_app_centric:
                description:
                    - App-centric network security capability for the Flow Controller.
                    - App-centric mode uses the traditional secured entity-based approach for Flow Network Security policies.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the app-centric network security capability is enabled for the Flow Controller.
                        type: bool
                    scale:
                        description:
                            - Scale parameters for the app-centric network security capability.
                        type: dict
                        suboptions:
                            security_policy_count:
                                description:
                                    - Number of app-centric security policies supported by the Flow Controller.
                                type: int
            security_analytics:
                description:
                    - Security analytics capability for the Flow Controller.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the security analytics capability is enabled for the Flow Controller.
                        type: bool
                    scale:
                        description:
                            - Scale parameters for the security analytics capability.
                        type: dict
                        suboptions:
                            analytics_retention_days:
                                description:
                                    - Retention period for security analytics data in days.
                                type: int
            containers:
                description:
                    - Containers capability for the Flow Controller.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the containers capability is enabled for the Flow Controller.
                        type: bool
                    scale:
                        description:
                            - Scale parameters for the containers capability.
                        type: dict
                        suboptions:
                            kubernetes_cluster_count:
                                description:
                                    - Number of Kubernetes clusters supported by the Flow Controller.
                                type: int
            network_security_rule_centric:
                description:
                    - Rule-centric network security capability for the Flow Controller.
                    - Rule-centric mode uses standard 5-tuple network definitions (source, destination, protocol, ports) for more explicit control.
                type: dict
                suboptions:
                    is_enabled:
                        description:
                            - Indicates whether the rule-centric network security capability is enabled for the Flow Controller.
                        type: bool
                    scale:
                        description:
                            - Scale parameters for the rule-centric network security capability.
                        type: dict
                        suboptions:
                            security_policy_count:
                                description:
                                    - Number of rule-centric security policies supported by the Flow Controller.
                                type: int
    metadata:
        description:
            - Metadata associated with this resource.
        type: dict
        required: false
        suboptions:
            owner_reference_id:
                description:
                    - A globally unique identifier that represents the owner of this resource.
                type: str
            owner_user_name:
                description:
                    - The userName of the owner of this resource.
                type: str
            project_reference_id:
                description:
                    - A globally unique identifier that represents the project this resource belongs to.
                type: str
            project_name:
                description:
                    - The name of the project this resource belongs to.
                type: str
            category_ids:
                description:
                    - A list of globally unique identifiers that represent all the categories the resource is associated with.
                type: list
                elements: str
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
- name: Update Flow Controller configuration
  nutanix.ncp.ntnx_flow_controller_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    vm_count: 1051
    subnet_count: 963
    capabilities:
      vlan_networking:
        is_enabled: true
      virtual_networking:
        is_enabled: true
        scale:
          vpc_count: 73
      network_security_app_centric:
        is_enabled: true
        scale:
          security_policy_count: 30
      security_analytics:
        is_enabled: false
        scale:
          analytics_retention_days: 19
      containers:
        is_enabled: true
        scale:
          kubernetes_cluster_count: 21
      network_security_rule_centric:
        is_enabled: true
        scale:
          security_policy_count: 71
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for updating the Flow Controller configuration.
        - If C(wait) is true, it will contain the Flow Controller configuration details after the update completes.
        - If C(wait) is false, it will contain the task details.
    type: dict
    returned: always
    sample:
        {
            "capabilities": {
                "containers": {
                    "is_enabled": true,
                    "scale": {
                        "kubernetes_cluster_count": 21
                    }
                },
                "network_security_app_centric": {
                    "is_enabled": true,
                    "scale": {
                        "address_group_count": 18,
                        "entity_group_count": 17,
                        "security_policy_count": 30,
                        "service_group_count": 97
                    }
                },
                "network_security_rule_centric": {
                    "is_enabled": true,
                    "scale": {
                        "address_group_count": 21,
                        "entity_group_count": 98,
                        "security_policy_count": 71,
                        "service_group_count": 73
                    }
                },
                "security_analytics": {
                    "is_enabled": false,
                    "scale": {
                        "analytics_retention_days": 19
                    }
                },
                "virtual_networking": {
                    "is_enabled": true,
                    "scale": {
                        "gateway_node_count": 17,
                        "load_balancer_count": 93,
                        "vpc_count": 73
                    }
                },
                "vlan_networking": {
                    "is_enabled": true
                }
            },
            "ext_id": "b2d3c4e5-6f7a-4b8c-9d0e-1f2a3b4c5d6e",
            "required_resources": [
                {
                    "cpu": 76,
                    "deployment_mode": "DEFAULT",
                    "disk_mib": 8,
                    "memory_mib": 16
                },
                {
                    "cpu": 152,
                    "deployment_mode": "HIGH_AVAILABILITY",
                    "disk_mib": 16,
                    "memory_mib": 32
                }
            ],
            "subnet_count": 963,
            "vm_count": 1051
        }
task_ext_id:
    description: The external ID of the task.
    type: str
    returned: always
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
changed:
    description: This indicates whether the task resulted in any changes
    type: bool
    returned: always
    sample: true
skipped:
    description: This indicates whether the task was skipped
    type: bool
    returned: when module is idempotent
    sample: true
failed:
    description: This indicates whether the task failed
    type: bool
    returned: always
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error or module is idempotent
    type: str
    sample: "Nothing to change."
error:
    description: This indicates the error message if any error occurred
    type: str
    returned: When an error occurs
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.network.api_client import (  # noqa: E402
    get_etag,
    get_flow_controller_config_api_instance,
)
from ..module_utils.v4.network.helpers import get_flow_controller_config  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

SDK_IMP_ERROR = None
try:
    import ntnx_networking_py_client as networking_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as networking_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")

# Server-computed, read-only fields that must be ignored during idempotency checks.
READ_ONLY_ATTRIBUTES = ("required_resources",)


def get_module_spec():
    virtual_networking_scale_spec = dict(
        vpc_count=dict(type="int"),
    )

    network_security_app_centric_scale_spec = dict(
        security_policy_count=dict(type="int"),
    )

    security_analytics_scale_spec = dict(
        analytics_retention_days=dict(type="int"),
    )

    containers_scale_spec = dict(
        kubernetes_cluster_count=dict(type="int"),
    )

    network_security_rule_centric_scale_spec = dict(
        security_policy_count=dict(type="int"),
    )

    vlan_networking_spec = dict(
        is_enabled=dict(type="bool"),
    )

    virtual_networking_spec = dict(
        is_enabled=dict(type="bool"),
        scale=dict(
            type="dict",
            options=virtual_networking_scale_spec,
            obj=networking_sdk.VirtualNetworkingScale,
        ),
    )

    network_security_app_centric_spec = dict(
        is_enabled=dict(type="bool"),
        scale=dict(
            type="dict",
            options=network_security_app_centric_scale_spec,
            obj=networking_sdk.NetworkSecurityAppCentricScale,
        ),
    )

    security_analytics_spec = dict(
        is_enabled=dict(type="bool"),
        scale=dict(
            type="dict",
            options=security_analytics_scale_spec,
            obj=networking_sdk.SecurityAnalyticsScale,
        ),
    )

    containers_spec = dict(
        is_enabled=dict(type="bool"),
        scale=dict(
            type="dict",
            options=containers_scale_spec,
            obj=networking_sdk.ContainersScale,
        ),
    )

    network_security_rule_centric_spec = dict(
        is_enabled=dict(type="bool"),
        scale=dict(
            type="dict",
            options=network_security_rule_centric_scale_spec,
            obj=networking_sdk.NetworkSecurityRuleCentricScale,
        ),
    )

    capabilities_spec = dict(
        vlan_networking=dict(
            type="dict",
            options=vlan_networking_spec,
            obj=networking_sdk.VlanNetworkingCapability,
        ),
        virtual_networking=dict(
            type="dict",
            options=virtual_networking_spec,
            obj=networking_sdk.VirtualNetworkingCapability,
        ),
        network_security_app_centric=dict(
            type="dict",
            options=network_security_app_centric_spec,
            obj=networking_sdk.NetworkSecurityAppCentricCapability,
        ),
        security_analytics=dict(
            type="dict",
            options=security_analytics_spec,
            obj=networking_sdk.SecurityAnalyticsCapability,
        ),
        containers=dict(
            type="dict",
            options=containers_spec,
            obj=networking_sdk.ContainersCapability,
        ),
        network_security_rule_centric=dict(
            type="dict",
            options=network_security_rule_centric_spec,
            obj=networking_sdk.NetworkSecurityRuleCentricCapability,
        ),
    )

    metadata_spec = dict(
        owner_reference_id=dict(type="str"),
        owner_user_name=dict(type="str"),
        project_reference_id=dict(type="str"),
        project_name=dict(type="str"),
        category_ids=dict(type="list", elements="str"),
    )

    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        vm_count=dict(type="int"),
        subnet_count=dict(type="int"),
        project_ext_id=dict(type="str"),
        capabilities=dict(
            type="dict",
            options=capabilities_spec,
            obj=networking_sdk.FlowControllerCapabilities,
        ),
        metadata=dict(
            type="dict",
            options=metadata_spec,
            obj=networking_sdk.Metadata,
        ),
    )
    return module_args


def check_flow_controller_config_idempotency(current_spec, update_spec):
    current = strip_internal_attributes(current_spec.to_dict())
    update = strip_internal_attributes(update_spec.to_dict())
    for field in READ_ONLY_ATTRIBUTES:
        current.pop(field, None)
        update.pop(field, None)
    return current == update


def update_flow_controller_config(module, result, api_instance):
    current_spec = get_flow_controller_config(module, api_instance)
    etag_value = get_etag(data=current_spec)
    if not etag_value:
        module.fail_json(
            msg="Failed to get etag value from the current Flow Controller config",
            **result,
        )

    sg = SpecGenerator(module)
    default_spec = deepcopy(current_spec)
    update_spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating spec for updating Flow Controller config",
            **result,
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_flow_controller_config_idempotency(current_spec, update_spec):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    kwargs = {"if_match": etag_value}
    resp = None
    try:
        resp = api_instance.update_flow_controller_config(body=update_spec, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating Flow Controller config",
        )

    task_ext_id = getattr(resp.data, "ext_id", None)
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        updated_config = get_flow_controller_config(module, api_instance)
        result["response"] = strip_internal_attributes(updated_config.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_networking_py_client"),
            exception=SDK_IMP_ERROR,
        )
    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }
    api_instance = get_flow_controller_config_api_instance(module)
    update_flow_controller_config(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
