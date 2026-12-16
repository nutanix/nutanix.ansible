#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_object_storage_configs_info_v2
short_description: Fetch Object Storage Configs info in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to fetch information about Object Storage Configs in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific Object Storage Config.
    - If C(ext_id) is not provided, list multiple Object Storage Configs optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get an Object Storage Config by ext_id) -
      Required Roles: Account Owner, Administrator, Multidomain Admin, Multidomain Viewer, Prism Admin, Prism Viewer,
      Project Admin, Project Manager, Self-Service Admin (deprecated), Super Admin, Virtual Machine Admin
    - >-
      B(List all the Object Storage Configs) -
      Required Roles: Account Owner, Administrator, Multidomain Admin, Multidomain Viewer, Prism Admin, Prism Viewer,
      Project Admin, Project Manager, Self-Service Admin (deprecated), Super Admin, Virtual Machine Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
  ext_id:
    description:
      - The external ID of the Object Storage Config.
    type: str
    required: false
  project_ext_id:
    description:
      - External ID of the project to which the Object Storage Config belongs.
      - Used only when listing Object Storage Configs.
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
- name: Get Object Storage Config using ext_id
  nutanix.ncp.ntnx_object_storage_configs_info_v2:
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
  register: result
  ignore_errors: true

- name: List all Object Storage Configs
  nutanix.ncp.ntnx_object_storage_configs_info_v2:
  register: result
  ignore_errors: true

- name: List Object Storage Configs with filter
  nutanix.ncp.ntnx_object_storage_configs_info_v2:
    filter: "name eq 'object_storage_config_ansible'"
  register: result
  ignore_errors: true

- name: List Object Storage Configs with limit
  nutanix.ncp.ntnx_object_storage_configs_info_v2:
    limit: 1
  register: result
  ignore_errors: true

- name: List all Object Storage Configs with fetch_all
  nutanix.ncp.ntnx_object_storage_configs_info_v2:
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
    - The response from the Nutanix PC Object Storage Configs info v4 API.
    - It can be a single Object Storage Config if External ID is provided.
    - List of multiple Object Storage Configs if External ID is not provided with optional filter or limit.
  returned: always
  type: dict
  sample:
    {
      "create_time": "2026-09-23T14:30:00+00:00",
      "description": "Object Storage Config created by Ansible",
      "ext_id": "84196575-327d-4ba5-9c78-9dff781217f4",
      "last_update_time": "2026-09-23T14:30:00+00:00",
      "links": null,
      "name": "object_storage_config_ansible",
      "owner_ext_id": "db38788e-b241-415e-92d9-abb944b6fca1",
      "project_ext_id": "c0cff7f0-28c8-49f7-9980-37c3cd5b31b4",
      "provider_config": {
        "bucket_name": "ansible-bucket",
        "cert_expiration_time": null,
        "end_point": "https://10.1.2.100"
      },
      "tenant_id": null
    }

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: false

error:
  description: This field typically holds information about if the task have errors that occurred during the task execution
  returned: when an error occurs
  type: str

failed:
  description: This field typically holds information about if the task have failed
  returned: always
  type: bool
  sample: false

msg:
  description: This indicates the message if any message occurred
  returned: When there is an error
  type: str
  sample: "Failed generating object storage configs info spec"

ext_id:
  description: External ID of the Object Storage Config
  returned: when external ID is provided
  type: str
  sample: "84196575-327d-4ba5-9c78-9dff781217f4"

total_available_results:
  description: The total number of available Object Storage Configs in PC.
  returned: when all Object Storage Configs are fetched
  type: int
  sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_object_storage_configs_api_instance,
)
from ..module_utils.v4.multidomain.helpers import (  # noqa: E402
    get_object_storage_config,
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
        project_ext_id=dict(type="str"),
    )

    return module_args


def get_object_storage_config_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_object_storage_config(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_object_storage_configs(module, api_instance, result):

    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object storage configs info spec", **result
        )

    if module.params.get("project_ext_id"):
        kwargs["X_Project_Id"] = module.params.get("project_ext_id")

    try:
        resp = list_entities(
            api_instance.list_object_storage_configs,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching object storage configs info",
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
    api_instance = get_object_storage_configs_api_instance(module)
    if module.params.get("ext_id"):
        get_object_storage_config_using_ext_id(module, api_instance, result)
    else:
        get_object_storage_configs(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
