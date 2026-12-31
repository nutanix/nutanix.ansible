#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_replication_jobs_info_v2
short_description: Fetch Nutanix Files data replication jobs info
version_added: "2.7.0"
description:
    - This module allows you to fetch information about Nutanix Files data replication jobs in Nutanix Prism Central.
    - If C(ext_id) is provided, fetch details of the specific replication job.
    - If C(ext_id) is not provided, list multiple replication jobs optionally filtered or paginated.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Get data replication job by ext_id) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - >-
      B(List data replication jobs) -
      Required Roles: Files Admin, Files Viewer, Prism Admin, Prism Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    ext_id:
        description:
            - The external identifier of the replication job.
            - If provided, the module fetches details of the specific replication job.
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
- name: Get a specific data replication job using ext_id
  nutanix.ncp.ntnx_replication_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
  register: result

- name: List all data replication jobs
  nutanix.ncp.ntnx_replication_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
  register: result

- name: List data replication jobs with filter
  nutanix.ncp.ntnx_replication_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    filter: "policyExtId eq '9c1e537d-6777-4c22-5d41-ddd0c3337aa9'"
  register: result

- name: List data replication jobs with limit
  nutanix.ncp.ntnx_replication_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    limit: 1
  register: result

- name: List all data replication jobs with fetch_all
  nutanix.ncp.ntnx_replication_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    fetch_all: true
  register: result
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix replication jobs info v4 API.
        - It can be a single replication job if External ID is provided.
        - List of multiple replication jobs if External ID is not provided with optional filter, limit, or fetch_all.
    returned: always
    type: dict
    sample:
        {
            "average_throughput_bps": 0,
            "bytes_transferred": 0,
            "create_time": "2026-12-30T10:15:20.123456+00:00",
            "end_time": "2026-12-30T10:20:45.654321+00:00",
            "estimated_bytes": 1048576,
            "ext_id": "9c1e537d-6777-4c22-5d41-ddd0c3337aa9",
            "is_delete_propagation_enabled": false,
            "is_schedule_missed": false,
            "method_name": "FULL",
            "number_of_estimated_files": 10,
            "number_of_files_failed": 0,
            "number_of_files_transferred": 10,
            "policy_ext_id": "6d2e2b4a-2d1a-4f1e-9c3a-1b2c3d4e5f60",
            "progress_percentage": 100,
            "replication_summary": {
                "bytes_replicated": 1048576,
                "files_replicated": 10
            },
            "source_file_server_ext_id": "a1b2c3d4-0000-1111-2222-333344445555",
            "source_mount_target_ext_id": "b2c3d4e5-0000-1111-2222-333344445555",
            "source_mount_target_path": "/share1",
            "start_time": "2026-12-30T10:15:30.123456+00:00",
            "status": "COMPLETED",
            "status_message": "Replication is complete",
            "target_file_server_ext_id": "c3d4e5f6-0000-1111-2222-333344445555",
            "target_mount_target_ext_id": "d4e5f6a7-0000-1111-2222-333344445555",
            "target_mount_target_path": "/share1"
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
    sample: "Api Exception raised while fetching replication jobs info"
ext_id:
    description: The external ID of the replication job.
    returned: when external ID is provided
    type: str
    sample: "9c1e537d-6777-4c22-5d41-ddd0c3337aa9"
total_available_results:
    description: The total number of available replication jobs in PC.
    returned: when all replication jobs are fetched
    type: int
    sample: 5
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_replication_jobs_api_instance,
)
from ..module_utils.v4.files.helpers import get_replication_job  # noqa: E402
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


def get_replication_job_using_ext_id(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    resp = get_replication_job(module, api_instance, ext_id)
    result["ext_id"] = ext_id
    result["response"] = strip_internal_attributes(resp.to_dict())


def get_replication_jobs(module, api_instance, result):
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating replication jobs info spec", **result)

    try:
        resp = list_entities(
            api_instance.list_replication_jobs,
            kwargs=kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching replication jobs info",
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
    api_instance = get_replication_jobs_api_instance(module)
    if module.params.get("ext_id"):
        get_replication_job_using_ext_id(module, api_instance, result)
    else:
        get_replication_jobs(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
