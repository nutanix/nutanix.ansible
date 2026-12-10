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
      B(Get a Replication Bandwidth Policy by ext_id) -
      Required Roles: Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List all the Replication Bandwidth Policies) -
      Required Roles: Disaster Recovery Admin, Disaster Recovery Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=data_protection)"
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
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c"
  register: result
  ignore_errors: true

- name: List all replication bandwidth policies
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List replication bandwidth policies with filter
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "name eq 'ansible-replication-bandwidth-policy'"
  register: result
  ignore_errors: true

- name: List replication bandwidth policies with limit
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all replication bandwidth policies with fetch_all
  nutanix.ncp.ntnx_replication_bandwidth_policies_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    fetch_all: true
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - The response from the Nutanix PC replication bandwidth policies info v4 API.
    - It can be a single replication bandwidth policy if External ID is provided.
    - List of multiple replication bandwidth policies if External ID is not provided with optional filter or limit.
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
  sample: "cf1a7c8e-3b1f-4f4e-8c0e-2f9a7f9b1d2c"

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
    total_available_results = resp.get("metadata").get("total_available_results")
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
