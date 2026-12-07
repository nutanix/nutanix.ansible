#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_replication_bandwidth_policies_info_v2
short_description: Fetch replication bandwidth policies info in Nutanix Prism Central
version_added: "2.7.0"
description:
  - This module allows you to fetch information about replication bandwidth policies in Nutanix Prism Central.
  - If C(ext_id) is provided, fetch details of the specific replication bandwidth policy.
  - If C(ext_id) is not provided, list multiple replication bandwidth policies optionally filtered or paginated.
  - This module uses PC v4 APIs based SDKs
notes:
  - >-
    This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
  - >-
    B(Get replication bandwidth policy by ext_id) -
    Required Roles: Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Super Admin
  - >-
    B(Get list of Replication Bandwidth Policies) -
    Required Roles: Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Super Admin
  - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
  ext_id:
    description:
      - The external ID of the replication bandwidth policy.
    type: str
extends_documentation_fragment:
  - nutanix.ncp.ntnx_credentials
  - nutanix.ncp.ntnx_info_v2
  - nutanix.ncp.ntnx_logger
  - nutanix.ncp.ntnx_proxy_v2
author:
  - Abhinav Bansal (@abhinavbansal29)
  - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Get replication bandwidth policy using ext_id
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    ext_id: "631a74b5-bc11-4622-90db-6c1138720cca"
  register: result
  ignore_errors: true

- name: List all replication bandwidth policies
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
  register: result
  ignore_errors: true

- name: List replication bandwidth policies with filter
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    filter: "name eq 'ProductionBandwidthPolicy'"
  register: result
  ignore_errors: true

- name: List replication bandwidth policies with limit
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all replication bandwidth policies with fetch_all
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix replication bandwidth policies info v4 API.
    - It can be a single replication bandwidth policy if External ID is provided.
    - List of multiple replication bandwidth policies if External ID is not provided with optional filter, limit, or fetch_all.
  returned: always
  type: dict
  sample:
    {
      "bandwidth_policy_configurations": [
        {
          "max_egress_rate": {
            "unit": "MEGA_BYTES_PER_SEC",
            "value": 1000
          },
          "schedule": {
            "days_of_week": [
              "SUNDAY"
            ],
            "end_time_of_day": "22h:00m",
            "start_time_of_day": "14h:30m"
          }
        }
      ],
      "ext_id": "631a74b5-bc11-4622-90db-6c1138720cca",
      "links": null,
      "name": "ProductionBandwidthPolicy",
      "owner_ext_id": "1f6dc939-f33f-42db-8a89-d534187a7fee",
      "source_location": {
        "domain_manager_ext_id": "1005ec76-410f-4993-8120-01e840c19402",
        "source_sub_location_ext_id": "11c02b47-ae86-403c-bf2d-ba6f8e1a0a97"
      },
      "target_locations": [
        {
          "domain_manager_ext_id": "356afba3-e6f8-4ff9-a016-57a8255afed1",
          "target_sub_locations": [
            {
              "cluster_ext_id": "099ec61e-299a-4952-bd19-b193f5c732fe",
              "recovery_point_store_ext_id": null
            }
          ]
        }
      ],
      "tenant_id": null
    }

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Api Exception raised while fetching replication bandwidth policies info"

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  type: str
  returned: when an error occurs

failed:
  description: This field typically holds information about if the task have failed
  returned: always
  type: bool
  sample: false

ext_id:
  description: External ID of the replication bandwidth policy
  type: str
  returned: when external ID is provided
  sample: "631a74b5-bc11-4622-90db-6c1138720cca"

total_available_results:
  description: The total number of available replication bandwidth policies in PC.
  type: int
  returned: when all replication bandwidth policies are fetched
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_replication_bandwidth_policies_api_instance,
)
from ..module_utils.v4.data_protection.helpers import (  # noqa: E402
    get_replication_bandwidth_policy,
)
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    list_entities,
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    module_args = dict(
        ext_id=dict(type="str"),
    )

    return module_args


def get_replication_bandwidth_policy_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_replication_bandwidth_policy(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_replication_bandwidth_policies(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating replication bandwidth policies info spec", **result
        )

    try:
        resp = list_entities(
            api_instance.list_replication_bandwidth_policies,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching replication bandwidth policies info",
        )

    resp = strip_internal_attributes(resp.to_dict())
    total_available_results = resp.get("metadata", {}).get("total_available_results")
    result["total_available_results"] = total_available_results
    resp = resp.get("data")

    if not resp:
        resp = []
    result["response"] = resp


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=False,
        mutually_exclusive=[
            ("ext_id", "filter"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_replication_bandwidth_policies_api_instance(module)
    if module.params.get("ext_id"):
        get_replication_bandwidth_policy_using_ext_id(module, api_instance, result)
    else:
        get_replication_bandwidth_policies(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
