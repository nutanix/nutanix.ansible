#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_file_server_recommendation_v2
short_description: Delete a file server recommendation in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to delete a recommendation for a file server in Nutanix Prism Central.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Delete a file server recommendation) -
      Required Roles: Files Admin, Prism Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=files)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(absent), the module will delete the file server recommendation.
            - If C(state) is C(present), the module will fail.
        type: str
        choices:
            - present
            - absent
        default: present
    file_server_ext_id:
        description:
            - The External ID of the file server.
        type: str
        required: true
    ext_id:
        description:
            - The External ID of the recommendation.
            - Required for the delete operation.
        type: str
        required: true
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
- name: Delete a file server recommendation
  nutanix.ncp.ntnx_file_server_recommendation_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    state: absent
    file_server_ext_id: "9e5d2c3b-1f4a-4e6b-8c7d-0a1b2c3d4e5f"
    ext_id: "63311404-8b2e-4dbf-9e33-7848cc88d330"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
  description:
    - Response for deleting the file server recommendation.
    - The delete API returns the operation metadata on success.
  returned: always
  type: dict
  sample:
    {
      "ext_id": "63311404-8b2e-4dbf-9e33-7848cc88d330"
    }

ext_id:
  description:
    - The external ID of the recommendation.
  returned: always
  type: str
  sample: "63311404-8b2e-4dbf-9e33-7848cc88d330"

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
  sample: "Recommendation with ext_id:63311404-8b2e-4dbf-9e33-7848cc88d330 will be deleted."
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.files.api_client import (  # noqa: E402
    get_recommendations_api_instance,
)
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():

    module_args = dict(
        file_server_ext_id=dict(type="str", required=True),
        ext_id=dict(type="str", required=True),
    )

    return module_args


def delete_recommendation(module, api_instance, result):
    ext_id = module.params.get("ext_id")
    file_server_ext_id = module.params.get("file_server_ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = "Recommendation with ext_id:{0} will be deleted.".format(ext_id)
        return

    resp = None
    try:
        resp = api_instance.delete_recommendation_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id
        )
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while deleting recommendation",
        )

    if resp is not None:
        result["response"] = strip_internal_attributes(resp.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        required_if=[
            ("state", "absent", ("ext_id", "file_server_ext_id")),
        ],
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "response": None, "failed": False}
    api_instance = get_recommendations_api_instance(module)
    state = module.params.get("state")
    if state == "present":
        module.fail_json(
            msg="This module only supports deletion. Set state to 'absent' to "
            "delete a file server recommendation.",
            **result,
        )
    else:
        delete_recommendation(module, api_instance, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
