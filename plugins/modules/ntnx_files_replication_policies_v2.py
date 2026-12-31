#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_files_replication_policies_v2
short_description: Create, Update and Delete Nutanix Files replication policies
version_added: "2.7.0"
description:
    - Create, Update and Delete a replication policy for Nutanix Files in Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a replication policy) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - >-
      B(Update a replication policy) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - >-
      B(Delete a replication policy) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - If C(state) is C(present) and C(ext_id) is not provided, the module will create a replication policy.
            - If C(state) is C(present) and C(ext_id) is provided, the module will update the replication policy.
            - If C(state) is C(absent) and C(ext_id) is provided, the module will delete the replication policy.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The external identifier of the replication policy.
            - Required for updating or deleting a replication policy.
        type: str
    name:
        description:
            - Name of the replication policy.
            - Required for create operation.
        type: str
    description:
        description:
            - Replication policy description.
        type: str
    type:
        description:
            - Type of the policy.
            - Required for create operation.
        type: str
        choices:
            - SMART_DR
            - DATA_SYNC
            - VDI_SYNC
            - METRO
    replication_configurations:
        description:
            - Replication configuration represents combination of file server entities involved in the replication policy,
              schedules, policy status and replication summary status.
            - For C(SMART_DR) the system supports a single replication configuration object per replication policy.
            - For C(DATA_SYNC) or C(VDI_SYNC), replication configurations are allowed between 1 and 10.
            - Required for create operation.
        type: list
        elements: dict
        suboptions:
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
                    - Cluster (ex. Prism element) External ID where the primary file server of the replication
                      configuration is registered.
                    - This is a required field in case of C(METRO) policy.
                type: str
            secondary_cluster_ext_id:
                description:
                    - Cluster (ex. Prism element) External ID where the secondary file server of the replication
                      configuration is registered.
                    - This is a required field in case of C(METRO) policy.
                type: str
            primary_domain_manager_ext_id:
                description:
                    - Domain manager (ex. Prism central) External ID where the primary file server of the replication
                      configuration is registered.
                    - This is a required field in case of multi Prism central policy, when primary file server is not
                      local to the Prism central.
                type: str
            secondary_domain_manager_ext_id:
                description:
                    - Domain manager (ex. Prism central) External ID where the secondary file server of the replication
                      configuration is registered.
                    - This is a required field in case of multi Prism central policy, when secondary file server is not
                      local to the Prism central.
                type: str
            replication_entities:
                description:
                    - A list of replication entities belonging to the replication configuration.
                type: list
                elements: dict
                suboptions:
                    primary_file_server_mount_target_ext_id:
                        description:
                            - The External ID of the mount target.
                        type: str
                    primary_file_server_mount_target_path:
                        description:
                            - Path of the nested mount target.
                        type: str
                    secondary_file_server_mount_target_ext_id:
                        description:
                            - The External ID of the mount target.
                        type: str
                    secondary_file_server_mount_target_path:
                        description:
                            - Path of the nested mount target.
                        type: str
                    exclude_dir_patterns:
                        description:
                            - Displays a list of wildcard-based patterns to exclude files and directories from replication.
                            - Used only for C(DATA_SYNC).
                        type: list
                        elements: str
            schedule:
                description:
                    - This contains the schedule for all the replication and snapshot jobs.
                    - This includes the policy's start time and replication frequency information.
                type: dict
                suboptions:
                    frequency:
                        description:
                            - The frequency at which data should be copied from source to target path.
                            - RPO (Integer values are multiplied by schedule type to get the next scheduled replication time).
                        type: int
                        required: true
                    schedule_interval:
                        description:
                            - Schedule interval enum values.
                        type: str
                        required: true
                        choices:
                            - YEAR
                            - MONTH
                            - WEEK
                            - DAY
                            - HOUR
                            - MINUTE
                            - SECOND
                    start_time:
                        description:
                            - Time of the day, the policy will be started.
                            - If the value is not set, the policy will be applicable immediately.
                        type: str
            should_cancel_ongoing_replication_jobs:
                description:
                    - This attribute indicates whether all replication jobs associated with the replication configuration
                      need to be aborted during the disable replication configuration operation.
                    - This field is ignored if used for any operation other than disabling the policy.
                type: bool
            recovery_plan_ext_id:
                description:
                    - The External ID of the recovery plan of the C(METRO) policy.
                type: str
            entity_dr_policy_ext_id:
                description:
                    - The External ID of the entity centric DR policy for the C(METRO) policy.
                type: str
            witness:
                description:
                    - Witness is a service enabled on a PC which can mediate between two sites to determine which one
                      is the master.
                    - This is applicable only for C(METRO) policy.
                type: dict
                suboptions:
                    ext_id:
                        description:
                            - External ID of the Witness service.
                        type: str
                        required: true
                    timeout_secs:
                        description:
                            - Maximum time in seconds that the witness must wait before initiating an unplanned failover
                              or pausing synchronous replication in the event of a primary or secondary location failure.
                        type: int
                        required: true
            network_mappings:
                description:
                    - Network mapping configuration for primary, recovery production and test networks.
                    - It takes maximum two entities, array index [0] is used for internal network, and [1] for external network.
                    - This is applicable only for C(METRO) policy.
                type: list
                elements: dict
                suboptions:
                    primary_network:
                        description:
                            - Production network on the primary location.
                        type: dict
                        required: true
                        suboptions:
                            subnet_reference:
                                description:
                                    - Reference of the subnet.
                                type: dict
                                required: true
                                suboptions:
                                    ext_id_reference:
                                        description:
                                            - Reference of the subnet by External ID.
                                        type: dict
                                        suboptions:
                                            ext_id:
                                                description:
                                                    - External ID of the entity.
                                                type: str
                                                required: true
                                    name_reference:
                                        description:
                                            - Reference of the subnet by name.
                                        type: dict
                                        suboptions:
                                            name:
                                                description:
                                                    - Name of the entity.
                                                type: str
                                                required: true
                            vpc_ext_id:
                                description:
                                    - External ID of the VPC. Applicable for VPC based subnets.
                                type: str
                            ip_config:
                                description:
                                    - IP configuration of the subnet.
                                type: dict
                                suboptions:
                                    ipv4:
                                        description:
                                            - IPv4 configuration of the subnet.
                                        type: dict
                                        suboptions:
                                            default_gateway_ip:
                                                description:
                                                    - Subnet gateway IP address.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - Subnet prefix length.
                                                type: int
                                                required: true
                                            ip_pool:
                                                description:
                                                    - Range of IPs for which the network mapping is applicable.
                                                type: dict
                                                suboptions:
                                                    start_ip:
                                                        description:
                                                            - Start IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                                                    end_ip:
                                                        description:
                                                            - End IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                    recovery_network:
                        description:
                            - Production network on the recovery location.
                        type: dict
                        required: true
                        suboptions:
                            subnet_reference:
                                description:
                                    - Reference of the subnet.
                                type: dict
                                required: true
                                suboptions:
                                    ext_id_reference:
                                        description:
                                            - Reference of the subnet by External ID.
                                        type: dict
                                        suboptions:
                                            ext_id:
                                                description:
                                                    - External ID of the entity.
                                                type: str
                                                required: true
                                    name_reference:
                                        description:
                                            - Reference of the subnet by name.
                                        type: dict
                                        suboptions:
                                            name:
                                                description:
                                                    - Name of the entity.
                                                type: str
                                                required: true
                            vpc_ext_id:
                                description:
                                    - External ID of the VPC. Applicable for VPC based subnets.
                                type: str
                            ip_config:
                                description:
                                    - IP configuration of the subnet.
                                type: dict
                                suboptions:
                                    ipv4:
                                        description:
                                            - IPv4 configuration of the subnet.
                                        type: dict
                                        suboptions:
                                            default_gateway_ip:
                                                description:
                                                    - Subnet gateway IP address.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - Subnet prefix length.
                                                type: int
                                                required: true
                                            ip_pool:
                                                description:
                                                    - Range of IPs for which the network mapping is applicable.
                                                type: dict
                                                suboptions:
                                                    start_ip:
                                                        description:
                                                            - Start IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                                                    end_ip:
                                                        description:
                                                            - End IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                    primary_test_network:
                        description:
                            - Test failback network on the primary location.
                        type: dict
                        suboptions:
                            subnet_reference:
                                description:
                                    - Reference of the subnet.
                                type: dict
                                required: true
                                suboptions:
                                    ext_id_reference:
                                        description:
                                            - Reference of the subnet by External ID.
                                        type: dict
                                        suboptions:
                                            ext_id:
                                                description:
                                                    - External ID of the entity.
                                                type: str
                                                required: true
                                    name_reference:
                                        description:
                                            - Reference of the subnet by name.
                                        type: dict
                                        suboptions:
                                            name:
                                                description:
                                                    - Name of the entity.
                                                type: str
                                                required: true
                            vpc_ext_id:
                                description:
                                    - External ID of the VPC. Applicable for VPC based subnets.
                                type: str
                            ip_config:
                                description:
                                    - IP configuration of the subnet.
                                type: dict
                                suboptions:
                                    ipv4:
                                        description:
                                            - IPv4 configuration of the subnet.
                                        type: dict
                                        suboptions:
                                            default_gateway_ip:
                                                description:
                                                    - Subnet gateway IP address.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - Subnet prefix length.
                                                type: int
                                                required: true
                                            ip_pool:
                                                description:
                                                    - Range of IPs for which the network mapping is applicable.
                                                type: dict
                                                suboptions:
                                                    start_ip:
                                                        description:
                                                            - Start IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                                                    end_ip:
                                                        description:
                                                            - End IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                    recovery_test_network:
                        description:
                            - Test network on the recovery location.
                        type: dict
                        suboptions:
                            subnet_reference:
                                description:
                                    - Reference of the subnet.
                                type: dict
                                required: true
                                suboptions:
                                    ext_id_reference:
                                        description:
                                            - Reference of the subnet by External ID.
                                        type: dict
                                        suboptions:
                                            ext_id:
                                                description:
                                                    - External ID of the entity.
                                                type: str
                                                required: true
                                    name_reference:
                                        description:
                                            - Reference of the subnet by name.
                                        type: dict
                                        suboptions:
                                            name:
                                                description:
                                                    - Name of the entity.
                                                type: str
                                                required: true
                            vpc_ext_id:
                                description:
                                    - External ID of the VPC. Applicable for VPC based subnets.
                                type: str
                            ip_config:
                                description:
                                    - IP configuration of the subnet.
                                type: dict
                                suboptions:
                                    ipv4:
                                        description:
                                            - IPv4 configuration of the subnet.
                                        type: dict
                                        suboptions:
                                            default_gateway_ip:
                                                description:
                                                    - Subnet gateway IP address.
                                                type: str
                                                required: true
                                            prefix_length:
                                                description:
                                                    - Subnet prefix length.
                                                type: int
                                                required: true
                                            ip_pool:
                                                description:
                                                    - Range of IPs for which the network mapping is applicable.
                                                type: dict
                                                suboptions:
                                                    start_ip:
                                                        description:
                                                            - Start IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                                                    end_ip:
                                                        description:
                                                            - End IP address of the pool range.
                                                        type: dict
                                                        required: true
                                                        suboptions:
                                                            value:
                                                                description:
                                                                    - The IPv4 address of the host.
                                                                type: str
                                                                required: true
                                                            prefix_length:
                                                                description:
                                                                    - The prefix length of the network to which this
                                                                      host IPv4 address belongs.
                                                                type: int
                    is_ip_mapping_enabled:
                        description:
                            - Indicates whether the static IPs of recovered VMs should be mapped according to the target
                              network and configured inside the guest VMs.
                        type: bool
    should_include_new_mount_targets:
        description:
            - This attribute denotes whether the new mount targets in the file server should be included in the
              replication policy.
            - This is applicable for C(SMART_DR).
        type: bool
    should_keep_deleted_files:
        description:
            - Flag to maintain deleted files or folders on the target that are deleted on the source.
            - This is applicable for C(DATA_SYNC).
        type: bool
    exclude_file_patterns:
        description:
            - Display a list of file patterns to exclude from the replication.
            - This is applicable for C(DATA_SYNC).
        type: list
        elements: str
    change_user_session_ownership_spec:
        description:
            - Configuration to change ownership of the impacted users from affected file server to a new file server.
            - This is applicable for update C(VDI_SYNC) policy.
        type: dict
        suboptions:
            current_owner_file_server_ext_id:
                description:
                    - The External ID of the file server from which ownership of impacted users is being released.
                type: str
                required: true
            new_owner_file_server_ext_id:
                description:
                    - The External ID of the file server that will take ownership of the impacted users from the other
                      file server.
                type: str
                required: true
    is_reverse:
        description:
            - A boolean flag to reverse the data replication configuration during a planned failover or to resume
              replication from the secondary site.
            - This configuration is applicable only for the C(SMART_DR) policy.
        type: bool
    should_replicate_final_delta:
        description:
            - A boolean flag to indicate whether a final delta should be replicated in case of a policy switch direction
              operation, or if a replication job has to be started immediately in case of an update policy operation.
            - This configuration is explicitly for smart dr policy.
        type: bool
    is_on_demand:
        description:
            - Boolean flag indicating whether the policy is an OnDemand policy (a policy which has no schedule).
        type: bool
    should_resume_synchronous_replication:
        description:
            - A boolean flag to be used only in the update C(METRO) policy workflow to resume synchronous replication
              when the C(METRO) policy is in C(OUT_OF_SYNC) state.
        type: bool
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
- name: Create a SMART_DR replication policy
  nutanix.ncp.ntnx_files_replication_policies_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: smart_dr_policy
    description: Replication policy created by Ansible
    type: SMART_DR
    should_include_new_mount_targets: true
    replication_configurations:
      - primary_file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
        secondary_file_server_ext_id: "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6"
        schedule:
          frequency: 1
          schedule_interval: HOUR
  register: result
  ignore_errors: true

- name: Update the replication policy
  nutanix.ncp.ntnx_files_replication_policies_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
    name: smart_dr_policy_updated
    description: Updated replication policy description
    type: SMART_DR
    should_include_new_mount_targets: false
    replication_configurations:
      - primary_file_server_ext_id: "aa94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c5"
        secondary_file_server_ext_id: "bb94f1e0-85e6-4e1a-9d4f-10a1f2a3b4c6"
        schedule:
          frequency: 2
          schedule_interval: HOUR
  register: result
  ignore_errors: true

- name: Delete the replication policy
  nutanix.ncp.ntnx_files_replication_policies_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting a replication policy.
        - If C(wait) is true and the operation is Create or Update, it will contain the replication policy details.
        - If C(wait) is false or the operation is Delete, it will contain the task details.
    returned: always
    type: dict
    sample:
        {
            "description": "Replication policy created by Ansible",
            "ext_id": "63311404-8b2e-4dbf-9e33-7848cc88d330",
            "name": "smart_dr_policy",
            "should_include_new_mount_targets": true,
            "type": "SMART_DR"
        }
task_ext_id:
    description:
        - The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
ext_id:
    description:
        - The external ID of the replication policy.
    returned: always
    type: str
    sample: "63311404-8b2e-4dbf-9e33-7848cc88d330"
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

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_etag,
    get_replication_policies_api_instance,
)
from ..module_utils.v4.files.helpers import get_replication_policy  # noqa: E402
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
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
    import ntnx_files_py_client as files_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as files_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    ipv4_address_spec = dict(
        value=dict(type="str", required=True),
        prefix_length=dict(type="int"),
    )

    ipv4_pool_spec = dict(
        start_ip=dict(
            type="dict",
            options=ipv4_address_spec,
            obj=files_sdk.IPv4Address,
            required=True,
        ),
        end_ip=dict(
            type="dict",
            options=ipv4_address_spec,
            obj=files_sdk.IPv4Address,
            required=True,
        ),
    )

    ipv4_config_spec = dict(
        default_gateway_ip=dict(type="str", required=True),
        prefix_length=dict(type="int", required=True),
        ip_pool=dict(type="dict", options=ipv4_pool_spec, obj=files_sdk.IPv4Pool),
    )

    ip_config_spec = dict(
        ipv4=dict(type="dict", options=ipv4_config_spec, obj=files_sdk.IPv4Config),
    )

    ext_id_reference_spec = dict(
        ext_id=dict(type="str", required=True),
    )

    name_reference_spec = dict(
        name=dict(type="str", required=True),
    )

    subnet_reference_spec = dict(
        ext_id_reference=dict(
            type="dict",
            options=ext_id_reference_spec,
            obj=files_sdk.ExtIdReference,
        ),
        name_reference=dict(
            type="dict",
            options=name_reference_spec,
            obj=files_sdk.NameReference,
        ),
    )

    network_config_spec = dict(
        subnet_reference=dict(
            type="dict",
            options=subnet_reference_spec,
            required=True,
            obj={
                "ext_id_reference": files_sdk.ExtIdReference,
                "name_reference": files_sdk.NameReference,
            },
            mutually_exclusive=[("ext_id_reference", "name_reference")],
        ),
        vpc_ext_id=dict(type="str"),
        ip_config=dict(type="dict", options=ip_config_spec, obj=files_sdk.IPConfig),
    )

    network_mapping_spec = dict(
        primary_network=dict(
            type="dict",
            options=network_config_spec,
            required=True,
            obj=files_sdk.NetworkConfig,
        ),
        recovery_network=dict(
            type="dict",
            options=network_config_spec,
            required=True,
            obj=files_sdk.NetworkConfig,
        ),
        primary_test_network=dict(
            type="dict",
            options=network_config_spec,
            obj=files_sdk.NetworkConfig,
        ),
        recovery_test_network=dict(
            type="dict",
            options=network_config_spec,
            obj=files_sdk.NetworkConfig,
        ),
        is_ip_mapping_enabled=dict(type="bool"),
    )

    witness_spec = dict(
        ext_id=dict(type="str", required=True),
        timeout_secs=dict(type="int", required=True),
    )

    schedule_spec = dict(
        frequency=dict(type="int", required=True),
        schedule_interval=dict(
            type="str",
            required=True,
            choices=["YEAR", "MONTH", "WEEK", "DAY", "HOUR", "MINUTE", "SECOND"],
            obj=files_sdk.ScheduleInterval,
        ),
        start_time=dict(type="str"),
    )

    replication_entity_spec = dict(
        primary_file_server_mount_target_ext_id=dict(type="str"),
        primary_file_server_mount_target_path=dict(type="str"),
        secondary_file_server_mount_target_ext_id=dict(type="str"),
        secondary_file_server_mount_target_path=dict(type="str"),
        exclude_dir_patterns=dict(type="list", elements="str"),
    )

    replication_configuration_spec = dict(
        primary_file_server_ext_id=dict(type="str", required=True),
        secondary_file_server_ext_id=dict(type="str"),
        primary_cluster_ext_id=dict(type="str"),
        secondary_cluster_ext_id=dict(type="str"),
        primary_domain_manager_ext_id=dict(type="str"),
        secondary_domain_manager_ext_id=dict(type="str"),
        replication_entities=dict(
            type="list",
            elements="dict",
            options=replication_entity_spec,
            obj=files_sdk.ReplicationEntity,
        ),
        schedule=dict(
            type="dict",
            options=schedule_spec,
            obj=files_sdk.ReplicationSchedule,
        ),
        should_cancel_ongoing_replication_jobs=dict(type="bool"),
        recovery_plan_ext_id=dict(type="str"),
        entity_dr_policy_ext_id=dict(type="str"),
        witness=dict(
            type="dict",
            options=witness_spec,
            obj=files_sdk.WitnessConfiguration,
        ),
        network_mappings=dict(
            type="list",
            elements="dict",
            options=network_mapping_spec,
            obj=files_sdk.NetworkMapping,
        ),
    )

    ownership_spec = dict(
        current_owner_file_server_ext_id=dict(type="str", required=True),
        new_owner_file_server_ext_id=dict(type="str", required=True),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        description=dict(type="str"),
        type=dict(
            type="str",
            choices=["SMART_DR", "DATA_SYNC", "VDI_SYNC", "METRO"],
            obj=files_sdk.ReplicationPolicyType,
        ),
        replication_configurations=dict(
            type="list",
            elements="dict",
            options=replication_configuration_spec,
            obj=files_sdk.ReplicationConfiguration,
        ),
        should_include_new_mount_targets=dict(type="bool"),
        should_keep_deleted_files=dict(type="bool"),
        exclude_file_patterns=dict(type="list", elements="str"),
        change_user_session_ownership_spec=dict(
            type="dict",
            options=ownership_spec,
            obj=files_sdk.OwnershipSpec,
        ),
        is_reverse=dict(type="bool"),
        should_replicate_final_delta=dict(type="bool"),
        is_on_demand=dict(type="bool"),
        should_resume_synchronous_replication=dict(type="bool"),
    )
    return module_args


def create_replication_policy(module, result, api_instance):
    validate_required_params(module, ["name", "type", "replication_configurations"])
    sg = SpecGenerator(module)
    default_spec = files_sdk.ReplicationPolicy()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create replication policy spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_replication_policy(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating replication policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(task_status)
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_replication_policy(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for replication policy"
                ),
                msg="Failed to get entity ext_id from task for replication policy",
            )
    result["changed"] = True


def check_replication_policy_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_replication_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    current_spec = get_replication_policy(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating replication policy", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(current_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update replication policy spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_replication_policy_idempotency(
        current_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_replication_policy_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating replication policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_replication_policy(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_replication_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Replication policy with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    current_spec = get_replication_policy(module, api_instance, ext_id)
    etag = get_etag(data=current_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting replication policy", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_replication_policy_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting replication policy",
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
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("name", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_files_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_replication_policies_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_replication_policy(module, result, api_instance)
        else:
            create_replication_policy(module, result, api_instance)
    else:
        delete_replication_policy(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
