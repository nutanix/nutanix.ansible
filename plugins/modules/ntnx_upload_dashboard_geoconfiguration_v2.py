#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_upload_dashboard_geoconfiguration_v2
short_description: Upload a dashboard geoconfiguration file in Nutanix Prism Central
version_added: "2.7.0"
description:
    - This module allows you to upload a dashboard geoconfiguration file in Nutanix Prism Central.
    - The uploaded geoconfiguration is applied to the global dashboard settings.
    - This module uses PC v4 APIs based SDKs
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Upload a dashboard geoconfiguration) -
      Required Roles: Intelligent Ops Admin, NCM Admin, Project Admin, Project Manager, Self-Service Admin (deprecated)
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=opsmgmt)"
options:
    state:
        description:
            - State of the module.
            - If C(state) is C(present), the module will upload the dashboard geoconfiguration file.
            - If C(state) is C(absent), the module will fail.
        type: str
        choices:
            - present
        default: present
    path:
        description:
            - Local path to the dashboard geoconfiguration file to upload.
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
- name: Upload dashboard geoconfiguration file
  nutanix.ncp.ntnx_upload_dashboard_geoconfiguration_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    validate_certs: false
    path: "/tmp/geoconfiguration.json"
  register: result
  ignore_errors: true
"""

RETURN = r"""
response:
    description:
        - Response for uploading the dashboard geoconfiguration.
        - It contains the uploaded dashboard geoconfiguration details.
    returned: always
    type: dict
    sample:
        {
            "layers": [
                {
                    "label": "Country",
                    "locations": [
                        {
                            "children": null,
                            "geometry": {
                                "coordinates": [
                                    77.209,
                                    28.6139
                                ],
                                "type": "POINT"
                            },
                            "id": "IN",
                            "label": "India",
                            "properties": null
                        }
                    ]
                }
            ]
        }
changed:
    description: This indicates whether the action resulted in any changes
    returned: always
    type: bool
    sample: true
skipped:
    description: This indicates whether the action was skipped
    returned: when the action is skipped in check mode
    type: bool
    sample: false
error:
    description: This indicates the error message if any error occurred
    returned: When an error occurs
    type: str
failed:
    description: This indicates whether the action failed
    returned: always
    type: bool
    sample: false
msg:
    description: This indicates the message if any message occurred
    returned: When there is an error or in check mode operation
    type: str
    sample: "Dashboard geoconfiguration file will be uploaded from path:/tmp/geoconfiguration.json"
"""

import traceback  # noqa: E402
import warnings  # noqa: E402

from ansible.module_utils.basic import missing_required_lib  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_module_v4 import BaseModuleV4  # noqa: E402
from ..module_utils.v4.opsmgmt.api_client import (  # noqa: E402
    get_dashboard_geoconfiguration_api_instance,
)
from ..module_utils.v4.utils import (  # noqa: E402
    raise_api_exception,
    strip_internal_attributes,
)

PATHLIB_IMP_ERROR = None
try:
    import pathlib  # noqa: E402
except ImportError:

    from ..module_utils.v4.sdk_mock import mock_sdk as pathlib  # noqa: E402

    PATHLIB_IMP_ERROR = traceback.format_exc()

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        state=dict(type="str", default="present", choices=["present"]),
        path=dict(type="str", required=True),
    )
    return module_args


def upload_dashboard_geoconfiguration(module, result, api_instance):
    path = module.params.get("path")
    file_path = pathlib.Path(path)
    if not file_path.is_file():
        return module.fail_json(
            msg="The path to the dashboard geoconfiguration file is invalid: {0}".format(
                path
            ),
            **result  # fmt: skip
        )

    if module.check_mode:
        result["skipped"] = True
        result["msg"] = (
            "Dashboard geoconfiguration file will be uploaded from path:{0}".format(
                path
            )
        )
        return

    resp = None
    try:
        resp = api_instance.upload_dashboard_geoconfiguration(path=file_path)
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while uploading dashboard geoconfiguration",
        )
    if resp is not None and getattr(resp, "data", None) is not None:
        result["response"] = strip_internal_attributes(resp.data.to_dict())
    result["changed"] = True


def run_module():
    module = BaseModuleV4(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
    )
    if PATHLIB_IMP_ERROR:
        module.fail_json(
            msg=missing_required_lib("pathlib"), exception=PATHLIB_IMP_ERROR
        )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    api_instance = get_dashboard_geoconfiguration_api_instance(module)
    upload_dashboard_geoconfiguration(module, result, api_instance)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
