#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_consistency_groups_info_v2
short_description: Fetch consistency groups info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about consistency groups in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific consistency group.
    - If C(ext_id) is not provided, list multiple consistency groups optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
      The required roles depend on the operation being performed.
    - >-
      B(Get Consistency Group) -
      Required Roles: CSI System, Disaster Recovery Admin, Disaster Recovery Viewer, Kubernetes Data Services System, Prism Admin, Prism Viewer,
      Project Manager, Self-Service Admin (Deprecated), Super Admin
    - >-
      B(List Consistency Groups) -
      Required Roles: CSI System, Disaster Recovery Admin, Disaster Recovery Viewer, Kubernetes Data Services System, Prism Admin, Prism Viewer,
      Project Manager, Self-Service Admin (Deprecated), Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=dataprotection)"
options:
    ext_id:
        description:
            - The external ID of the consistency group.
            - If provided, the module fetches the specific consistency group details.
        type: str
        required: false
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
- name: Get consistency group using ext_id
  nutanix.ncp.ntnx_consistency_groups_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
  register: result
  ignore_errors: true

- name: List all consistency groups
  nutanix.ncp.ntnx_consistency_groups_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result
  ignore_errors: true

- name: List consistency groups with filter
  nutanix.ncp.ntnx_consistency_groups_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "ownerExtId eq '00000000-0000-0000-0000-000000000000'"
  register: result
  ignore_errors: true

- name: List consistency groups with limit
  nutanix.ncp.ntnx_consistency_groups_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result
  ignore_errors: true

- name: List all consistency groups with fetch_all
  nutanix.ncp.ntnx_consistency_groups_info_v2:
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
        - The response from the Nutanix PC consistency groups info v4 API.
        - It can be a single consistency group if External ID is provided.
        - List of multiple consistency groups if External ID is not provided with optional filter or limit.
    returned: always
    type: dict
    sample:
        {
            "cluster_ext_id": "000661bb-17eb-544a-145e-5254001255b1",
            "ext_id": "57adcab7-3b0a-35e3-a6ee-e5c6c1022707",
            "links": null,
            "members": [
                {
                    "entity_ext_id": "41f68193-0b43-449e-4cc1-44f30800b716",
                    "entity_type": "VM"
                }
            ],
            "name": "consistency_group_ansible",
            "owner_ext_id": "00000000-0000-0000-0000-000000000000",
            "project_ext_id": null,
            "protection_policy_ext_id": null,
            "tenant_id": null
        }
changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false
error:
    description: This field typically holds information about if the task have errors that occurred during the task execution
    type: str
    returned: when an error occurs
failed:
    description: This field typically holds information about if the task have failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Failed generating consistency groups info spec"
ext_id:
    description: External ID of the consistency group.
    type: str
    returned: when external ID is provided
    sample: "57adcab7-3b0a-35e3-a6ee-e5c6c1022707"
total_available_results:
    description: The total number of available consistency groups in PC.
    type: int
    returned: when all consistency groups are fetched
    sample: 4
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.data_protection.api_client import (  # noqa: E402
    get_consistency_group_api_instance,
)
from ..module_utils.v4.data_protection.helpers import (  # noqa: E402
    get_consistency_group,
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


def get_consistency_group_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_consistency_group(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_consistency_groups(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating consistency groups info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_consistency_groups,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching consistency groups info",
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
    api_instance = get_consistency_group_api_instance(module)
    if module.params.get("ext_id"):
        get_consistency_group_using_ext_id(module, api_instance, result)
    else:
        get_consistency_groups(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
