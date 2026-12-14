#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
module: ntnx_object_stores_bucket_migrations_v2
short_description: Create, Update, Delete a bucket migration for a Nutanix Object store
version_added: "2.7.0"
description:
    - Create a bucket migration to migrate data to a Nutanix Object store.
    - Update an existing bucket migration under the given Object store.
    - Delete a bucket migration under the given Object store.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user
      performing the operation.
    - >-
      B(Create a bucket migration) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - >-
      B(Update a bucket migration) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - >-
      B(Delete a bucket migration) -
      Required Roles: Objects Admin, Objects Editor, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=objects)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present) and C(ext_id) is not provided, the module
              will create the bucket migration.
            - If C(state) is C(present) and C(ext_id) is provided, the module will
              update the bucket migration.
            - If C(state) is C(absent) and C(ext_id) is provided, the module will
              delete the bucket migration.
        type: str
        choices:
            - present
            - absent
        default: present
    ext_id:
        description:
            - The External ID of the bucket migration in the Object store.
            - Required for update and delete operations.
        type: str
        required: false
    object_store_ext_id:
        description:
            - The External ID of the Object store.
        type: str
        required: true
    source_data_movement_target_ext_id:
        description:
            - The External ID of the source data movement target used for bucket
              migration.
            - Required for create operation.
        type: str
        required: false
    source_bucket:
        description:
            - The source bucket on the source data movement target for the bucket
              migration.
            - Required for create operation.
        type: str
        required: false
    target_bucket:
        description:
            - The target bucket on the object store for the bucket migration.
            - Required for create operation.
        type: str
        required: false
    bucket_migration_state:
        description:
            - The current state of the bucket migration.
            - Mapped to the API C(state) field on create and update.
            - This is separate from the module C(state) parameter
              (C(present)/C(absent)).
            - The state can be one of IDLE, QUEUED, RUNNING, and related
              migration job states.
        type: str
        choices:
            - IDLE
            - QUEUED
            - RUNNING
            - PAUSED
            - CANCELLED
            - FAILED
            - COMPLETED
            - SUCCEEDED
            - COMPLETED_WITH_ERRORS
            - DEFAULT
        required: false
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
- name: Create a bucket migration
  nutanix.ncp.ntnx_object_stores_bucket_migrations_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    source_data_movement_target_ext_id: "00062664-c65f-f854-65af-7cc25581f458"
    source_bucket: "source-bucket-1"
    target_bucket: "target-bucket-1"
  register: result

- name: Update a bucket migration
  nutanix.ncp.ntnx_object_stores_bucket_migrations_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
    source_data_movement_target_ext_id: "00062664-c65f-f854-65af-7cc25581f458"
    source_bucket: "source-bucket-1"
    target_bucket: "target-bucket-1-updated"
  register: result

- name: Update a bucket migration state
  nutanix.ncp.ntnx_object_stores_bucket_migrations_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
    bucket_migration_state: PAUSED
  register: result

- name: Delete a bucket migration
  nutanix.ncp.ntnx_object_stores_bucket_migrations_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    object_store_ext_id: "7e69f898-227f-4b37-bdd3-cccd5f46fc96"
    ext_id: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for creating, updating, or deleting a bucket migration.
        - If C(wait) is true and the operation is Create or Update, it will contain
          the bucket migration details.
        - If C(wait) is false or the operation is Delete, it will contain the task
          details.
    returned: always
    type: dict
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

task_ext_id:
    description: The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
    description: The external ID of the bucket migration.
    returned: always
    type: str
    sample: "8e36bec3-b4a4-427a-b54f-600604fd1e4c"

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
    returned: When there is an error, module is idempotent or in check mode operation
    type: str
    sample: "Api Exception raised while creating object store bucket migration"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.objects.api_client import (  # noqa: E402
    get_bucket_migrations_api_instance,
    get_etag,
)
from ..module_utils.v4.objects.helpers import get_bucket_migration  # noqa: E402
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
    import ntnx_objects_py_client as objects_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as objects_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


BUCKET_MIGRATION_STATE_CHOICES = [
    "IDLE",
    "QUEUED",
    "RUNNING",
    "PAUSED",
    "CANCELLED",
    "FAILED",
    "COMPLETED",
    "SUCCEEDED",
    "COMPLETED_WITH_ERRORS",
    "DEFAULT",
]


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present", "absent"]),
        ext_id=dict(type="str"),
        object_store_ext_id=dict(type="str", required=True),
        source_data_movement_target_ext_id=dict(type="str"),
        source_bucket=dict(type="str"),
        target_bucket=dict(type="str"),
        bucket_migration_state=dict(
            type="str", choices=BUCKET_MIGRATION_STATE_CHOICES
        ),
    )
    return module_args


def _params_without_state(module):
    """Ansible's ``state`` param collides with the SDK's ``BucketMigration.state``
    field (IDLE/QUEUED/RUNNING/...), so drop it before feeding params to the
    SpecGenerator. Map ``bucket_migration_state`` onto SDK ``state`` when set.
    The Ansible state param has already been dispatched by run_module()."""
    attr = deepcopy(module.params)
    attr.pop("state", None)
    bucket_migration_state = attr.pop("bucket_migration_state", None)
    if bucket_migration_state is not None:
        attr["state"] = bucket_migration_state
    return attr


def create_bucket_migration(module, bucket_migrations_api, result):
    validate_required_params(
        module,
        ["source_data_movement_target_ext_id", "source_bucket", "target_bucket"],
    )
    object_store_ext_id = module.params.get("object_store_ext_id")

    sg = SpecGenerator(module)
    default_spec = objects_sdk.BucketMigration()
    spec, err = sg.generate_spec(obj=default_spec, attr=_params_without_state(module))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store bucket migration create spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    try:
        resp = bucket_migrations_api.create_bucket_migration(
            objectStoreExtId=object_store_ext_id, body=spec
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating object store bucket migration",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())
        ext_id = get_entity_ext_id_from_task(
            task_status, rel=TASK_CONSTANTS.RelEntityType.BUCKET_MIGRATION
        )
        if ext_id:
            resp = get_bucket_migration(
                module, bucket_migrations_api, object_store_ext_id, ext_id
            )
            result["ext_id"] = ext_id
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for bucket migration"
                ),
                msg="Failed to get entity ext_id from task for bucket migration",
            )
    result["changed"] = True


def check_bucket_migration_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_bucket_migration(module, bucket_migrations_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    old_spec = get_bucket_migration(
        module, bucket_migrations_api, object_store_ext_id, ext_id
    )

    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(
        obj=deepcopy(old_spec), attr=_params_without_state(module)
    )
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating object store bucket migration update spec",
            **result,
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_bucket_migration_idempotency(old_spec.to_dict(), update_spec.to_dict()):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating object store bucket migration",
            **result,
        )
    kwargs = {"if_match": etag}

    try:
        resp = bucket_migrations_api.update_bucket_migration_by_id(
            objectStoreExtId=object_store_ext_id,
            extId=ext_id,
            body=update_spec,
            **kwargs,
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating object store bucket migration",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_bucket_migration(
            module, bucket_migrations_api, object_store_ext_id, ext_id
        )
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_bucket_migration(module, bucket_migrations_api, result):
    object_store_ext_id = module.params.get("object_store_ext_id")
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Bucket migration with ext_id: {0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_bucket_migration(
        module, bucket_migrations_api, object_store_ext_id, ext_id
    )
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting object store bucket migration",
            **result,
        )
    kwargs = {"if_match": etag}

    try:
        resp = bucket_migrations_api.delete_bucket_migration_by_id(
            objectStoreExtId=object_store_ext_id, extId=ext_id, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting object store bucket migration",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id, True)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id",)),
            ("state", "present", ("source_bucket", "ext_id"), True),
        ],
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_objects_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }
    bucket_migrations_api = get_bucket_migrations_api_instance(module)
    state = module.params.get("state")
    if state == "absent":
        delete_bucket_migration(module, bucket_migrations_api, result)
    elif module.params.get("ext_id"):
        update_bucket_migration(module, bucket_migrations_api, result)
    else:
        create_bucket_migration(module, bucket_migrations_api, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
