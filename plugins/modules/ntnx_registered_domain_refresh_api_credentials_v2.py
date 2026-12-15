#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_registered_domain_refresh_api_credentials_v2
short_description: Refresh the API credentials for a registered domain
version_added: "2.7.0"
description:
    - Refreshes the API credentials for the registered domain using its external identifier.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Refresh the API credentials of the registered domain) -
      Required Roles: Internal Super Admin, Nutanix Central Admin, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=multi_domain_management)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will refresh the API credentials for the registered domain.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    ext_id:
        description:
            - External identifier of the registered domain.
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
- name: Refresh the API credentials of a registered domain
  nutanix.ncp.ntnx_registered_domain_refresh_api_credentials_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    ext_id: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"
  register: result
"""

RETURN = r"""
response:
    description:
        - Response for refreshing the API credentials of the registered domain.
        - If C(wait) is true, it will contain the final task payload after completion.
        - If C(wait) is false, it will contain the initial task details.
    returned: always
    type: dict
    sample:
        {
            "ext_id": "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"
        }

changed:
    description: This indicates whether the task resulted in any changes
    returned: always
    type: bool
    sample: true

task_ext_id:
    description: The external ID of the task.
    returned: always
    type: str
    sample: "ZXJnb24=:90458bc7-a12b-4616-ac66-562fdb00c209"

ext_id:
    description: The external ID of the registered domain.
    returned: always
    type: str
    sample: "89d47c5b-5b3d-4f5d-bbc0-ef205a2ae19e"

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
    returned: When there is an error
    type: str
    sample: "Api Exception raised while refreshing API credentials for registered domain"
"""

import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.multidomain.api_client import (  # noqa: E402
    get_registered_domains_api_instance,
)
from ..module_utils.v4.prism.tasks import wait_for_completion  # noqa: E402
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        ext_id=dict(type="str", required=True),
    )
    return module_args


def refresh_api_credentials(module, registered_domains, result):
    ext_id = module.params.get("ext_id")
    result["ext_id"] = ext_id

    if module.check_mode:
        result["msg"] = (
            "API credentials for registered domain with ext_id:{0} will be"
            " refreshed.".format(ext_id)
        )
        return

    resp = None
    try:
        resp = registered_domains.refresh_api_credentials(extId=ext_id)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while refreshing API credentials for registered domain",
        )

    task_ext_id = resp.data.ext_id
    result["task_ext_id"] = task_ext_id
    result["response"] = strip_internal_attributes(resp.data.to_dict())
    if task_ext_id and module.params.get("wait"):
        task_status = wait_for_completion(module, task_ext_id)
        result["response"] = strip_internal_attributes(task_status.to_dict())

    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )

    remove_param_with_none_value(module.params)
    result = {
        "changed": False,
        "failed": False,
        "response": None,
    }

    registered_domains = get_registered_domains_api_instance(module)
    refresh_api_credentials(module, registered_domains, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
