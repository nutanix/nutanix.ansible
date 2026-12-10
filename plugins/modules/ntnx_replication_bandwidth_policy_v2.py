#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_replication_bandwidth_policy_v2
short_description: Create, Update, Delete replication bandwidth policies in Nutanix Prism Central
version_added: "2.7.0"
description:
  - This module allows you to create, update, and delete replication bandwidth policies in Nutanix Prism Central.
  - A replication bandwidth policy defines the maximum egress bandwidth for replication traffic
    from a source cluster to target locations, and the schedules during which each limit applies.
  - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create a Replication Bandwidth Policy) -
      Required Roles: Disaster Recovery Admin, Prism Admin, Super Admin
    - >-
      B(Update a Replication Bandwidth Policy) -
      Required Roles: Disaster Recovery Admin, Prism Admin, Super Admin
    - >-
      B(Delete a Replication Bandwidth Policy) -
      Required Roles: Disaster Recovery Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=data_protection)"
options:
  state:
    description:
      - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create replication bandwidth policy.
      - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update replication bandwidth policy.
      - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete replication bandwidth policy.
    type: str
    required: false
    choices:
      - present
      - absent
    default: present
  ext_id:
    description:
      - The external ID of the replication bandwidth policy.
      - Required for update and delete operations.
    type: str
    required: false
  name:
    description:
      - The name of the replication bandwidth policy.
      - It must be unique and describe the purpose or scope of the policy.
      - Required for create operation.
    type: str
    required: false
  source_location:
    description:
      - The source location of the policy; the domain manager and cluster from which data is replicated.
      - It is immutable after creation and cannot be updated.
      - Required for create operation.
    type: dict
    required: false
    suboptions:
      domain_manager_ext_id:
        description:
          - The External ID of the source domain manager.
          - It must be the Prism Central that receives the request.
        type: str
        required: true
      source_sub_location_ext_id:
        description:
          - The External ID of the sub-location (cluster) where the data resides.
        type: str
        required: true
  target_locations:
    description:
      - List of target locations to which this policy applies.
      - The same target domain manager can appear in more than one entry.
      - Required for create operation.
    type: list
    elements: dict
    required: false
    suboptions:
      domain_manager_ext_id:
        description:
          - The External ID of the domain manager managing the target location.
        type: str
        required: true
      target_sub_locations:
        description:
          - List of sub-locations (clusters or recovery point stores) on the target domain manager
            that serve as replication targets for the replication bandwidth policy.
          - If not provided, it is populated with all clusters and recovery point stores registered
            with the domain manager provided in the target location, except the source cluster.
        type: list
        elements: dict
        required: false
        suboptions:
          cluster_ext_id:
            description:
              - The External ID of the target cluster.
              - Mutually exclusive with C(recovery_point_store_ext_id).
            type: str
            required: false
          recovery_point_store_ext_id:
            description:
              - The External ID of the target recovery point store.
              - Mutually exclusive with C(cluster_ext_id).
            type: str
            required: false
  bandwidth_policy_configurations:
    description:
      - Bandwidth configurations for the policy.
      - Each sets an egress limit and an optional schedule.
      - At most one configuration can omit the schedule; it applies outside all scheduled windows.
      - Required for create operation.
    type: list
    elements: dict
    required: false
    suboptions:
      max_egress_rate:
        description:
          - A composite object representing the bandwidth limit,
            combining a numeric value and its corresponding unit.
        type: dict
        required: false
        suboptions:
          value:
            description:
              - The bandwidth limit, in the specified unit.
              - The effective limit must be between 2 MB/s and 100 GB/s, where 1 GB/s equals 1024 MB/s.
            type: int
            required: true
          unit:
            description:
              - The unit of measurement for the bandwidth rate.
            type: str
            required: false
            choices:
              - MEGA_BYTES_PER_SEC
              - GIGA_BYTES_PER_SEC
      schedule:
        description:
          - A schedule that defines a specific time range and the days of the week during which
            the configured bandwidth limits are active.
        type: dict
        required: false
        suboptions:
          start_time_of_day:
            description:
              - The time of day, in UTC, at which the schedule becomes active, formatted as HHh:MMm (for example, 14h:30m).
              - It has no date component.
            type: str
            required: true
          end_time_of_day:
            description:
              - The time of day, in UTC, at which the schedule becomes inactive, formatted as HHh:MMm (for example, 22h:00m).
              - It must be later than the start time on the same day.
            type: str
            required: true
          days_of_week:
            description:
              - List of days of the week when this schedule entry is active.
              - This attribute is required whenever a schedule is specified.
            type: list
            elements: str
            required: true
            choices:
              - SUNDAY
              - MONDAY
              - TUESDAY
              - WEDNESDAY
              - THURSDAY
              - FRIDAY
              - SATURDAY
  wait:
    description:
      - Wait for the task to complete.
    type: bool
    required: false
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
- name: Create replication bandwidth policy
  nutanix.ncp.ntnx_replication_bandwidth_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "ansible-replication-bandwidth-policy"
    source_location:
      domain_manager_ext_id: "18553f0f-7b41-4115-bf42-2f698fbe7523"
      source_sub_location_ext_id: "000647b8-ddb3-6bbb-0000-000000028f57"
    target_locations:
      - domain_manager_ext_id: "28663f0f-7b41-4115-bf42-2f698fbe7524"
        target_sub_locations:
          - cluster_ext_id: "000648c9-eec4-7ccc-0000-000000039g68"
    bandwidth_policy_configurations:
      - max_egress_rate:
          value: 100
          unit: "MEGA_BYTES_PER_SEC"
        schedule:
          start_time_of_day: "08h:00m"
          end_time_of_day: "18h:00m"
          days_of_week:
            - MONDAY
            - TUESDAY
            - WEDNESDAY
            - THURSDAY
            - FRIDAY
  register: result
  ignore_errors: true

- name: Update replication bandwidth policy
  nutanix.ncp.ntnx_replication_bandwidth_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c"
    name: "ansible-replication-bandwidth-policy-updated"
    source_location:
      domain_manager_ext_id: "18553f0f-7b41-4115-bf42-2f698fbe7523"
      source_sub_location_ext_id: "000647b8-ddb3-6bbb-0000-000000028f57"
    target_locations:
      - domain_manager_ext_id: "28663f0f-7b41-4115-bf42-2f698fbe7524"
        target_sub_locations:
          - cluster_ext_id: "000648c9-eec4-7ccc-0000-000000039g68"
    bandwidth_policy_configurations:
      - max_egress_rate:
          value: 2
          unit: "GIGA_BYTES_PER_SEC"
  register: result
  ignore_errors: true

- name: Delete replication bandwidth policy
  nutanix.ncp.ntnx_replication_bandwidth_policy_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting replication bandwidth policy.
    - If C(wait) is true and the operation is Create or Update, it will contain the replication bandwidth policy details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "bandwidth_policy_configurations": [
          {
              "max_egress_rate": {
                  "unit": "MEGA_BYTES_PER_SEC",
                  "value": 100
              },
              "schedule": {
                  "days_of_week": [
                      "MONDAY",
                      "TUESDAY",
                      "WEDNESDAY",
                      "THURSDAY",
                      "FRIDAY"
                  ],
                  "end_time_of_day": "18h:00m",
                  "start_time_of_day": "08h:00m"
              }
          }
      ],
      "ext_id": "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c",
      "links": null,
      "name": "ansible-replication-bandwidth-policy",
      "owner_ext_id": "00000000-0000-0000-0000-000000000000",
      "source_location": {
          "domain_manager_ext_id": "18553f0f-7b41-4115-bf42-2f698fbe7523",
          "source_sub_location_ext_id": "000647b8-ddb3-6bbb-0000-000000028f57"
      },
      "target_locations": [
          {
              "domain_manager_ext_id": "28663f0f-7b41-4115-bf42-2f698fbe7524",
              "target_sub_locations": [
                  {
                      "cluster_ext_id": "000648c9-eec4-7ccc-0000-000000039g68",
                      "recovery_point_store_ext_id": null
                  }
              ]
          }
      ],
      "tenant_id": null
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the replication bandwidth policy.
  returned: always
  type: str
  sample: "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c"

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
  returned: When there is an error, module is idempotent or check mode (in delete operation)
  type: str
  sample: "Api Exception raised while creating replication bandwidth policy"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_etag,
    get_replication_bandwidth_policies_api_instance,
)
from ..module_utils.v4.data_protection.helpers import (  # noqa: E402
    get_replication_bandwidth_policy,
)
from ..module_utils.v4.prism.tasks import (  # noqa: E402
    get_entity_ext_id_from_task,
    wait_for_completion,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    raise_unsupported_update_fields,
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

    source_location_spec = dict(
        domain_manager_ext_id=dict(type="str", required=True),
        source_sub_location_ext_id=dict(type="str", required=True),
    )

    target_sub_location_spec = dict(
        cluster_ext_id=dict(type="str", required=False),
        recovery_point_store_ext_id=dict(type="str", required=False),
    )

    target_location_spec = dict(
        domain_manager_ext_id=dict(type="str", required=True),
        target_sub_locations=dict(
            type="list",
            elements="dict",
            options=target_sub_location_spec,
            obj=data_protection_sdk.TargetSubLocation,
            mutually_exclusive=[("cluster_ext_id", "recovery_point_store_ext_id")],
            required=False,
        ),
    )

    bandwidth_rate_spec = dict(
        value=dict(type="int", required=True),
        unit=dict(
            type="str",
            required=False,
            choices=["MEGA_BYTES_PER_SEC", "GIGA_BYTES_PER_SEC"],
            obj=data_protection_sdk.BandwidthUnit,
        ),
    )

    bandwidth_schedule_spec = dict(
        start_time_of_day=dict(type="str", required=True),
        end_time_of_day=dict(type="str", required=True),
        days_of_week=dict(
            type="list",
            elements="str",
            required=True,
            choices=[
                "SUNDAY",
                "MONDAY",
                "TUESDAY",
                "WEDNESDAY",
                "THURSDAY",
                "FRIDAY",
                "SATURDAY",
            ],
        ),
    )

    bandwidth_policy_configuration_spec = dict(
        max_egress_rate=dict(
            type="dict",
            options=bandwidth_rate_spec,
            obj=data_protection_sdk.BandwidthRate,
            required=False,
        ),
        schedule=dict(
            type="dict",
            options=bandwidth_schedule_spec,
            obj=data_protection_sdk.BandwidthSchedule,
            required=False,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        source_location=dict(
            type="dict",
            options=source_location_spec,
            obj=data_protection_sdk.SourceLocationSpec,
        ),
        target_locations=dict(
            type="list",
            elements="dict",
            options=target_location_spec,
            obj=data_protection_sdk.TargetLocationSpec,
        ),
        bandwidth_policy_configurations=dict(
            type="list",
            elements="dict",
            options=bandwidth_policy_configuration_spec,
            obj=data_protection_sdk.BandwidthPolicyConfigurationSpec,
        ),
    )
    return module_args


def create_replication_bandwidth_policy(module, result, api_instance):
    validate_required_params(
        module,
        [
            "name",
            "source_location",
            "target_locations",
            "bandwidth_policy_configurations",
        ],
    )
    sg = SpecGenerator(module)
    default_spec = data_protection_sdk.ReplicationBandwidthPolicy()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create replication bandwidth policy spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_replication_bandwidth_policy(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating replication bandwidth policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.REPLICATION_BANDWIDTH_POLICY
        )
        if not ext_id:
            ext_id = get_entity_ext_id_from_task(task_status)
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_replication_bandwidth_policy(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for Replication Bandwidth Policy"
                ),
                msg="Failed to get entity ext_id from task for Replication Bandwidth Policy",
            )
    result["changed"] = True


def check_replication_bandwidth_policy_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_replication_bandwidth_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_replication_bandwidth_policy(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating replication bandwidth policy", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update replication bandwidth policy spec", **result
        )

    raise_unsupported_update_fields(module, old_spec, update_spec, ["source_location"])

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_replication_bandwidth_policy_idempotency(
        old_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_replication_bandwidth_policy_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating replication bandwidth policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_replication_bandwidth_policy(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_replication_bandwidth_policy(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = (
            "Replication bandwidth policy with ext_id:{0} will be deleted.".format(
                ext_id
            )
        )
        return

    old_spec = get_replication_bandwidth_policy(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting replication bandwidth policy", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_replication_bandwidth_policy_by_id(
            extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting replication bandwidth policy",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(task_status.to_dict())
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
            msg=missing_required_lib("ntnx_dataprotection_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_replication_bandwidth_policies_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_replication_bandwidth_policy(module, result, api_instance)
        else:
            create_replication_bandwidth_policy(module, result, api_instance)
    else:
        delete_replication_bandwidth_policy(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
