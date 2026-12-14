#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
module: ntnx_object_stores_bucket_migration_jobs_info_v2
short_description: Get Object store bucket migration jobs info
version_added: "2.7.0"
description:
    - Fetch details of a bucket migration job when C(ext_id) is provided.
    - Fetch a list of jobs for a bucket migration in an Object store when
      C(ext_id) is not provided, optionally filtered, paginated, or sorted.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user
      performing the operation.
    - >-
      B(Get details of a bucket migration job) -
      Required Roles: Objects Admin, Objects Editor, Objects Viewer, Prism Admin, Super Admin
    - >-
      B(Get a list of bucket migration jobs) -
      Required Roles: Objects Admin, Objects Editor, Objects Viewer, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=object_storage_management)"
options:
    object_store_ext_id:
        description:
            - The External ID of the Object store.
        type: str
        required: true
    bucket_migration_ext_id:
        description:
            - The External ID of the bucket migration in the Object store.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the bucket migration job.
            - If provided, fetches the specific bucket migration job; otherwise lists
              the bucket migration jobs.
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
- name: Get details of a bucket migration job
  nutanix.ncp.ntnx_object_stores_bucket_migration_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    bucket_migration_ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
  register: result

- name: List all jobs for a bucket migration
  nutanix.ncp.ntnx_object_stores_bucket_migration_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    bucket_migration_ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
  register: result

- name: List bucket migration jobs with filter
  nutanix.ncp.ntnx_object_stores_bucket_migration_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    bucket_migration_ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
    filter: "failedObjectCount eq 0"
  register: result

- name: List bucket migration jobs with limit
  nutanix.ncp.ntnx_object_stores_bucket_migration_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    bucket_migration_ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
    limit: 1
  register: result

- name: List all bucket migration jobs with fetch_all
  nutanix.ncp.ntnx_object_stores_bucket_migration_jobs_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    bucket_migration_ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
    fetch_all: true
  register: result
"""

RETURN = r"""
response:
    description:
        - The response from the Nutanix bucket migration jobs info v4 API.
        - It can be a single bucket migration job if External ID is provided.
        - List of multiple bucket migration jobs if External ID is not provided
          with optional filter, limit, or fetch_all.
    type: dict
    returned: always
    sample:
        {
            "end_time": "2025-01-23T14:35:00+00:00",
            "error": null,
            "ext_id": "8e36bec3-b4a4-427a-b54f-600604fd1e4c",
            "failed_object_count": 0,
            "job_number": 1,
            "links": null,
            "migrated_bytes": 2001120010,
            "migrated_object_count": 1970,
            "progress_percentage": 100,
            "start_time": "2025-01-23T14:30:00+00:00",
            "state": "COMPLETE",
            "tenant_id": null
        }

ext_id:
    description: The external ID of the bucket migration job.
    returned: when C(ext_id) is provided
    type: str
    sample: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"

changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false

msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching object store bucket migration jobs info"

error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str

failed:
    description: This indicates whether the task failed
    returned: always
    type: bool
    sample: false

total_available_results:
    description: The total number of available bucket migration jobs for the given bucket migration
    type: int
    returned: when bucket migration jobs are listed
    sample: 3
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.objects.api_client import (  # noqa: E402
    get_bucket_migration_jobs_api_instance,
)
from ..module_utils.v4.objects.helpers import get_bucket_migration_job  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    list_entities,
    raise_api_exception,
    strip_internal_attributes,
)

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        object_store_ext_id=dict(type="str", required=True),
        bucket_migration_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str"),
    )
    return module_args


def get_bucket_migration_job_by_ext_id(module, bucket_migration_jobs_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    bucket_migration_ext_id = module.params.get("bucket_migration_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    resp = get_bucket_migration_job(
        module,
        bucket_migration_jobs_api,
        object_store_ext_id,
        bucket_migration_ext_id,
        ext_id,
    )
    result["response"] = strip_internal_attributes(resp.to_dict())


def list_bucket_migration_jobs(module, bucket_migration_jobs_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    bucket_migration_ext_id = module.params.get("bucket_migration_ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params)

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store bucket migration jobs info Spec",
            **result,
        )
    try:
        resp = list_entities(
            bucket_migration_jobs_api.list_bucket_migration_jobs,
            kwargs=kwargs,
            objectStoreExtId=object_store_ext_id,
            bucketMigrationExtId=bucket_migration_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching object store bucket migration jobs info",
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
    bucket_migration_jobs_api = get_bucket_migration_jobs_api_instance(module)
    if module.params.get("ext_id"):
        get_bucket_migration_job_by_ext_id(module, bucket_migration_jobs_api, result)
    else:
        list_bucket_migration_jobs(module, bucket_migration_jobs_api, result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
