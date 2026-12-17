#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_local_domain_v2
short_description: Register or unregister a local domain with Nutanix Central
version_added: "2.7.0"
description:
    - Register a domain (Prism Central) with Nutanix Central, establishing a connection
      between Prism Central and their corresponding Nutanix Central components.
    - Unregister the domain from Nutanix Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Register Local Domain) -
      Required Roles: Internal Super Admin, Prism Admin, Super Admin
    - >-
      B(Unregister Local Domain) -
      Required Roles: Internal Super Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multidomain)"
options:
    state:
        description:
            - If C(state) is C(present), the module will register the local domain with Nutanix Central.
            - If C(state) is C(absent), the module will unregister the local domain from Nutanix Central.
        type: str
        choices:
            - present
            - absent
        default: present
    domain_ext_id:
        description:
            - Unique identifier for the Prism Central.
            - Required when registering the local domain.
        type: str
        required: false
    identity_provider_ext_id:
        description:
            - Identity provider unique identifier. Identity provider can be directory-service or SAML based identity provider.
            - Required when registering the local domain.
        type: str
        required: false
    target_url:
        description:
            - Prism Central should use this URL to communicate with Nutanix Central.
            - Required when registering the local domain.
        type: str
        required: false
    credentials:
        description:
            - Contains details about credentials to be used by the registered domain (i.e. Prism Central) to talk to Nutanix Central.
            - Required when registering the local domain.
        type: dict
        required: false
        suboptions:
            api_key:
                description:
                    - API key which is used by Prism Central as authentication for Nutanix Central communication.
                type: str
                required: true
            key_id:
                description:
                    - This is used by Prism Central to form authentication token for Nutanix Central communication.
                type: str
                required: true
    tenant_ext_id:
        description:
            - Unique identifier of the tenant.
            - Required when registering the local domain.
        type: str
        required: false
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
- name: Register local domain with Nutanix Central
  nutanix.ncp.ntnx_local_domain_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: present
    domain_ext_id: "4bc266e4-5498-43d6-a1e1-f8ac2c243727"
    identity_provider_ext_id: "426e552c-5a6d-4f33-bf4c-7248ec0911bd"
    target_url: "https://nutanix-central.example.com"
    tenant_ext_id: "f450d1f8-0d64-48f6-8ccc-476c28beba95"
    credentials:
      api_key: "example-api-key"
      key_id: "a8b23a49-e874-483d-85df-71782f4e0d75"
  register: result

- name: Unregister local domain from Nutanix Central
  nutanix.ncp.ntnx_local_domain_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
  register: result
"""

RETURN = r"""
response:
  description:
      - Response for registering or unregistering the local domain.
      - If C(wait) is true and the operation is register, it will contain the local domain details.
      - If C(wait) is false or the operation is unregister, it will contain the task details.
  returned: always
  type: dict
  sample:
    {
      "name": "my-domain",
      "target_url": "https://nutanix-central.example.com",
      "location": {
          "ext_id": "a1b2c3d4-e5f6-7890-abcd-ef1234567890",
          "name": "San Jose",
          "state": "California",
          "country": "USA",
          "coordinates": {
              "latitude": 45.79998676012279,
              "longitude": 45.57185558566464
          },
          "links": null,
          "tenant_id": null
      },
      "registration_status": {
          "state": "REGISTERED",
          "error_stage": null,
          "days_to_expiry": 21,
          "identity_provider_ext_id": "b41ab06d-e9d7-4660-9beb-f35a200b0033"
      },
      "connection_status": null
    }

task_ext_id:
  description:
    - The external ID of the task.
  returned: always
  type: str
  sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

changed:
  description: This indicates whether the task resulted in any changes
  returned: always
  type: bool
  sample: true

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
  returned: When there is an error or in check mode operation
  type: str
  sample: "Local domain will be unregistered."
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_local_domain_api_instance,
)
from ..module_utils.v4.multidomain.helpers import get_local_domain  # noqa: E402
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.spec_generator import SpecGenerator  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
    validate_required_params,
)

SDK_IMP_ERROR = None
try:
    import ntnx_multidomain_py_client as multidomain_sdk  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as multidomain_sdk  # noqa: E402

    SDK_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    credentials_spec = dict(
        api_key=dict(type="str", required=True, no_log=True),
        key_id=dict(type="str", required=True),
    )

    module_args = dict(
        domain_ext_id=dict(type="str"),
        identity_provider_ext_id=dict(type="str"),
        target_url=dict(type="str"),
        credentials=dict(
            type="dict",
            options=credentials_spec,
            obj=multidomain_sdk.RegistrationCredentials,
        ),
        tenant_ext_id=dict(type="str"),
    )

    return module_args


def register_local_domain(module, result, api_instance):
    validate_required_params(
        module,
        [
            "domain_ext_id",
            "identity_provider_ext_id",
            "target_url",
            "credentials",
            "tenant_ext_id",
        ],
    )
    sg = SpecGenerator(module)
    default_spec = multidomain_sdk.LocalDomainRegistrationSpec()
    spec, err = sg.generate_spec(obj=default_spec)
    if err:
        result["error"] = err
        module.fail_json(msg="Failed generating register local domain spec", **result)

    if module.check_mode:
        result["response"] = strip_internal_attributes(spec.to_dict())
        return

    resp = None
    try:
        resp = api_instance.register_local_domain(body=spec)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while registering local domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        wait_for_completion(module, task_ext_id)
        resp = get_local_domain(module, api_instance)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def unregister_local_domain(module, result, api_instance):
    if module.check_mode:
        result["msg"] = "Local domain will be unregistered."
        return

    resp = None
    try:
        resp = api_instance.unregister_local_domain()
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while unregistering local domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        resp = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if SDK_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("ntnx_multidomain_py_client"),
            exception=SDK_IMP_ERROR,
        )

    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_local_domain_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        register_local_domain(module, result, api_instance)
    else:
        unregister_local_domain(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
