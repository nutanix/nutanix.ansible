#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_object_storage_config_v2
short_description: Create, Update, Delete Object Storage Configs in Nutanix Prism Central
version_added: "2.7.0"
description:
    - Create, Update, Delete Object Storage Configs in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Create an Object Storage Config) -
      Required Roles: Account Owner, Administrator, Multidomain Admin, Prism Admin, Project Admin, Project Manager,
      Self-Service Admin (deprecated), Super Admin, Virtual Machine Admin
    - >-
      B(Update an Object Storage Config) -
      Required Roles: Account Owner, Administrator, Multidomain Admin, Prism Admin, Project Admin, Project Manager,
      Self-Service Admin (deprecated), Super Admin, Virtual Machine Admin
    - >-
      B(Delete an Object Storage Config) -
      Required Roles: Account Owner, Administrator, Multidomain Admin, Prism Admin, Project Admin, Project Manager,
      Self-Service Admin (deprecated), Super Admin, Virtual Machine Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
  state:
    description:
      - If C(state) is set to C(present) and C(ext_id) is not provided then the operation will be create Object Storage Config.
      - If C(state) is set to C(present) and C(ext_id) is provided then the operation will be update Object Storage Config.
      - If C(state) is set to C(absent) and C(ext_id) is provided then the operation will be delete Object Storage Config.
    type: str
    required: false
    choices:
      - present
      - absent
    default: present
  ext_id:
    description:
      - The external ID of the Object Storage Config.
      - Required for update and delete operations.
    type: str
    required: false
  name:
    description:
      - The user-defined name of the Object Storage Config.
      - Required for create operation.
    type: str
    required: false
  description:
    description:
      - The user-defined description of the Object Storage Config.
    type: str
    required: false
  project_ext_id:
    description:
      - External ID of the project to which the Object Storage Config belongs.
      - This value can only be set during creation and cannot be updated.
      - Required for create operation.
    type: str
    required: false
  provider_config:
    description:
      - Provider-specific connection details and credentials for this Object Storage Config.
      - Secret keys and CA certificates are write-only and will never be returned in any GET or List response.
      - Required for create operation.
    type: dict
    required: false
    suboptions:
      nutanix_objects:
        description:
          - Connection details for a Nutanix Objects endpoint.
        type: dict
        required: true
        suboptions:
          end_point:
            description:
              - Complete endpoint URL of the Nutanix Objects account including protocol (http/https) and hostname or IP address.
              - This value can only be set during creation and cannot be updated.
            type: str
            required: true
          access_key:
            description:
              - Access key of the Nutanix Objects account.
            type: str
            required: true
          secret_key:
            description:
              - Secret key of the Nutanix Objects account.
              - Write-only and never returned in GET or List responses.
            type: str
            required: true
          ca_certificate:
            description:
              - PEM-encoded CA certificate used to validate the object store endpoint.
              - Write-only and never returned in GET or List responses.
            type: str
            required: false
          bucket_name:
            description:
              - Optional bucket name.
              - If set, this config is bucket-level, credentials are scoped to that bucket only, and a Content Repository
                that selects this config inherits it.
              - If omitted, this config is instance-level and a bucket is created for the Content Repository using the
                Content Repository External ID.
              - This value can only be set during creation and cannot be updated.
            type: str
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
- name: Create Object Storage Config
  nutanix.ncp.ntnx_object_storage_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    name: "object_storage_config_ansible"
    description: "Object Storage Config created by Ansible"
    project_ext_id: "c0cff7f0-28c8-49f7-9980-37c3cd5b31b4"
    provider_config:
      nutanix_objects:
        end_point: "https://10.1.2.100"
        access_key: "access_key_example_value"
        secret_key: "secret_key_example_value"
        bucket_name: "ansible-bucket"
  register: result
  ignore_errors: true

- name: Update Object Storage Config
  nutanix.ncp.ntnx_object_storage_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
    name: "object_storage_config_ansible_updated"
    description: "Object Storage Config updated by Ansible"
    provider_config:
      nutanix_objects:
        end_point: "https://10.1.2.100"
        access_key: "access_key_updated_value"
        secret_key: "secret_key_updated_value"
  register: result
  ignore_errors: true

- name: Delete Object Storage Config
  nutanix.ncp.ntnx_object_storage_config_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    ext_id: "84196575-327d-4ba5-9c78-9dff781217f4"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for creating, updating, or deleting Object Storage Config.
    - If C(wait) is true and the operation is Create or Update, it will contain the Object Storage Config details.
    - If C(wait) is false or the operation is Delete, it will contain the task details.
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

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
  description:
    - The external ID of the Object Storage Config.
  returned: always
  type: str
  sample: "84196575-327d-4ba5-9c78-9dff781217f4"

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
  sample: "Api Exception raised while creating object storage config"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402
from copy import deepcopy  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.constants import Tasks as TASK_CONSTANTS  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_etag,
    get_object_storage_configs_api_instance,
)
from ..module_utils.v4.multidomain.helpers import (  # noqa: E402
    get_object_storage_config,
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
    import ntnx_multidomain_py_client as sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    nutanix_objects_spec = dict(
        end_point=dict(type="str", required=True),
        access_key=dict(type="str", required=True, no_log=True),
        secret_key=dict(type="str", required=True, no_log=True),
        ca_certificate=dict(type="str", required=False, no_log=True),
        bucket_name=dict(type="str", required=False),
    )

    provider_config_spec = dict(
        nutanix_objects=dict(
            type="dict",
            required=True,
            options=nutanix_objects_spec,
            obj=sdk.NutanixObjects,
        ),
    )

    module_args = dict(
        ext_id=dict(type="str"),
        name=dict(type="str"),
        description=dict(type="str"),
        project_ext_id=dict(type="str"),
        provider_config=dict(
            type="dict",
            options=provider_config_spec,
            obj={"nutanix_objects": sdk.NutanixObjects},
        ),
    )
    return module_args


def create_object_storage_config(module, result, api_instance):
    validate_required_params(module, ["name", "project_ext_id", "provider_config"])
    sg = SpecGenerator(module)
    default_spec = sdk.ObjectStorageConfig()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating create object storage config spec", **result
        )

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.create_object_storage_config(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while creating object storage config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        ext_id = get_entity_ext_id_from_task(
            task_status,
            rel=TASK_CONSTANTS.RelEntityType.OBJECT_STORAGE_CONFIG,
        )
        if ext_id:
            result["ext_id"] = ext_id
            resp = get_object_storage_config(module, api_instance, ext_id)
            result["response"] = strip_internal_attributes(resp.to_dict())
        else:
            raise_api_exception(
                module=module,
                exception=Exception(
                    "Failed to get entity ext_id from task for Object Storage Config"
                ),
                msg="Failed to get entity ext_id from task for Object Storage Config",
            )
    result["changed"] = True


def check_object_storage_config_idempotency(old_spec, update_spec):
    old_spec = strip_internal_attributes(old_spec)
    update_spec = strip_internal_attributes(update_spec)
    return old_spec == update_spec


def update_object_storage_config(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id
    old_spec = get_object_storage_config(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for updating object storage config", **result
        )
    kwargs = {"if_match": etag}
    sg = SpecGenerator(module)
    update_spec, err = sg.generate_spec(obj=deepcopy(old_spec))
    if err:
        result["error"] = err
        module.fail_json(
            msg="Failed generating update object storage config spec", **result
        )

    raise_unsupported_update_fields(module, old_spec, update_spec, ["project_ext_id"])

    if module.check_mode:
        result["response"] = strip_internal_attributes(update_spec.to_dict())
        return

    if check_object_storage_config_idempotency(
        old_spec.to_dict(), update_spec.to_dict()
    ):
        result["skipped"] = True
        module.exit_json(msg="Nothing to change.", **result)

    resp = None
    try:
        resp = api_instance.update_object_storage_config_by_id(
            extId=ext_id, body=update_spec, **kwargs
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while updating object storage config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_object_storage_config(module, api_instance, ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def delete_object_storage_config(module, result, api_instance):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Object storage config with ext_id:{0} will be deleted.".format(
            ext_id
        )
        return

    old_spec = get_object_storage_config(module, api_instance, ext_id)
    etag = get_etag(data=old_spec)
    if not etag:
        return module.fail_json(
            "Unable to fetch etag for deleting object storage config", **result
        )
    kwargs = {"if_match": etag}
    resp = None
    try:
        resp = api_instance.delete_object_storage_config_by_id(extId=ext_id, **kwargs)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting object storage config",
        )
    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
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
            msg=missing_required_lib("ntnx_multidomain_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_object_storage_configs_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        if module.params.get("ext_id"):
            update_object_storage_config(module, result, api_instance)
        else:
            create_object_storage_config(module, result, api_instance)
    else:
        delete_object_storage_config(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
