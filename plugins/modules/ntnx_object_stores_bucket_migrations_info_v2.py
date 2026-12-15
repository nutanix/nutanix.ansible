#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
module: ntnx_object_stores_bucket_migrations_info_v2
short_description: Get Object store bucket migrations info
version_added: "2.7.0"
description:
    - Fetch details of a bucket migration when C(ext_id) is provided.
    - Fetch a list of the bucket migrations configured in an Object store when
      C(ext_id) is not provided with optional filters.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user
      performing the operation.
    - >-
      B(Get details of a bucket migration) -
      Required Roles: Objects Admin, Objects Editor, Objects Viewer, Prism Admin, Super Admin
    - >-
      B(Get a list of bucket migrations for an Object store) -
      Required Roles: Objects Admin, Objects Editor, Objects Viewer, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=objects)"
options:
    object_store_ext_id:
        description:
            - The External ID of the Object store.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the bucket migration in the Object store.
            - If provided, fetches the specific bucket migration; otherwise lists
              bucket migrations.
        type: str
        required: false
    expand:
        description:
            - A URL query parameter that allows clients to request related
              resources when a resource that satisfies a particular request is
              retrieved.
            - Supported expand value is C(currentJob).
            - Applies only when listing bucket migrations (when C(ext_id) is not
              provided).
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
- name: Get details of a bucket migration
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    ext_id: "a1352721-9ade-4a39-a338-7569e57f3afc"
  register: result

- name: List all bucket migrations for an object store
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
  register: result

- name: List bucket migrations with filter
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    filter: "sourceBucket eq 'source-bucket-1'"
  register: result

- name: List bucket migrations with limit
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    limit: 1
  register: result

- name: List all bucket migrations with fetch_all
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    fetch_all: true
  register: result

- name: List bucket migrations with expand
  nutanix.ncp.ntnx_object_stores_bucket_migrations_info_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    object_store_ext_id: "cda893b8-2aee-34bf-817d-d2ee6026790b"
    expand: "currentJob"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for fetching object store bucket migrations info.
        - Bucket migration details if C(ext_id) is provided.
        - List of bucket migrations if C(ext_id) is not provided with optional filters.
    type: dict
    returned: always
    sample:
        {
            "creation_time": "2025-01-23T14:30:00+00:00",
            "current_job_ext_id": "d0d2bbe0-c309-4fc2-b8ef-bd6abaebf2fd",
            "ext_id": "8e36bec3-b4a4-427a-b54f-600604fd1e4c",
            "links": null,
            "source_bucket": "source-bucket-1",
            "source_data_movement_target_ext_id": "00062664-c65f-f854-65af-7cc25581f458",
            "state": "IDLE",
            "target_bucket": "target-bucket-1",
            "tenant_id": null,
            "total_migrated_bytes": 2001120010,
            "total_migrated_object_count": 1970
        }

ext_id:
    description: The external ID of the bucket migration.
    returned: when C(ext_id) is provided
    type: str
    sample: "a1352721-9ade-4a39-a338-7569e57f3afc"

changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: false

msg:
    description: This indicates the message if any message occurred
    returned: When there is an error
    type: str
    sample: "Api Exception raised while fetching object store bucket migrations info"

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
    description: The total number of available bucket migrations for the given object store
    type: int
    returned: when bucket migrations are listed
    sample: 3
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.objects.api_client import (  # noqa: E402
    get_bucket_migrations_api_instance,
)
from ..module_utils.v4.objects.helpers import get_bucket_migration  # noqa: E402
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
        ext_id=dict(type="str"),
        expand=dict(type="str"),
    )
    return module_args


def get_bucket_migration_by_ext_id(module, bucket_migrations_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    resp = get_bucket_migration(
        module, bucket_migrations_api, object_store_ext_id, ext_id
    )
    result["response"] = strip_internal_attributes(resp.to_dict())


def list_bucket_migrations(module, bucket_migrations_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    sg = SpecGenerator(module)
    kwargs, err = sg.get_info_spec(attr=module.params, extra_params=["expand"])

    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store bucket migrations info Spec",
            **result,
        )
    try:
        resp = list_entities(
            bucket_migrations_api.list_bucket_migrations,
            kwargs=kwargs,
            objectStoreExtId=object_store_ext_id,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching object store bucket migrations info",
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
            ("ext_id", "expand"),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    bucket_migrations_api = get_bucket_migrations_api_instance(module)
    if module.params.get("ext_id"):
        get_bucket_migration_by_ext_id(module, bucket_migrations_api, result)
    else:
        list_bucket_migrations(module, bucket_migrations_api, result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
