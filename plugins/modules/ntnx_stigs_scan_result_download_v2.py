#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import absolute_import, division, print_function

__metaclass__ = type

DOCUMENTATION = r"""
---
module: ntnx_stigs_scan_result_download_v2
short_description: Download STIG scan result file
version_added: "2.7.0"
description:
    - Download the generated Security Technical Implementation Guide (STIG) scan result file.
    - The STIG scan result is returned as an C(application/octet-stream) binary stream and saved to a local file.
    - The local downloaded file path is returned under C(response.path).
    - This module uses PC v4 APIs based SDKs.
notes:
    - >-
      This module requires the following Nutanix IAM roles to be assigned to the user performing the operation.
    - >-
      B(Download Stig Scan Result) -
      Required Roles: Prism Admin, Prism Viewer, Security Dashboard Admin, Security Dashboard Viewer, Super Admin
    - "Ref: U(https://developers.nutanix.com/api-reference?namespace=security)"
options:
    dest:
        description:
            - Local destination file path where the downloaded STIG scan result file should be saved.
            - The parent directory is created if it does not already exist.
            - If not provided, the file is saved to the SDK default download location and that path is returned.
        type: path
    read_timeout:
        description: Read timeout in milliseconds for API calls.
        type: int
        required: false
        default: 30000
extends_documentation_fragment:
    - nutanix.ncp.ntnx_credentials
    - nutanix.ncp.ntnx_logger
    - nutanix.ncp.ntnx_proxy_v2
author:
    - Abhinav Bansal (@abhinavbansal29)
    - George Ghawali (@george-ghawali)
"""

EXAMPLES = r"""
- name: Download the STIG scan result file
  nutanix.ncp.ntnx_stigs_scan_result_download_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
  register: result

- name: Download the STIG scan result file to a specific destination path
  nutanix.ncp.ntnx_stigs_scan_result_download_v2:
    nutanix_host: "{{ ip }}"
    nutanix_username: "{{ username }}"
    nutanix_password: "{{ password }}"
    dest: "/tmp/stig_scan_result.zip"
  register: result
"""

RETURN = r"""
response:
    description: A dict containing the local path of the downloaded STIG scan result file.
    type: dict
    returned: always
    sample:
        {
            "path": "/tmp/stig_scan_result.zip"
        }

changed:
    description: This indicates whether the task resulted in any changes.
    returned: always
    type: bool
    sample: false

msg:
    description: Message returned in check mode.
    returned: in check mode
    type: str
    sample: "STIG scan result file will be downloaded to destination path:/tmp/stig_scan_result.zip"

failed:
    description: This field indicates whether the task failed.
    returned: always
    type: bool
    sample: false
"""

import os  # noqa: E402
import shutil  # noqa: E402
import warnings  # noqa: E402

from ..module_utils.utils import remove_param_with_none_value  # noqa: E402
from ..module_utils.v4.base_info_module import BaseInfoModule  # noqa: E402
from ..module_utils.v4.security.api_client import get_stigs_api_instance  # noqa: E402
from ..module_utils.v4.security.helpers import download_stig_scan_result  # noqa: E402

# Suppress the InsecureRequestWarning
warnings.filterwarnings("ignore", message="Unverified HTTPS request is being made")


def get_module_spec():
    module_args = dict(
        dest=dict(type="path"),
    )
    return module_args


def download_stig_scan_result_file(module, stigs_api, result):
    dest = module.params.get("dest")

    if module.check_mode:
        if dest:
            result["msg"] = (
                "STIG scan result file will be downloaded to destination "
                "path:{0}".format(dest)
            )
            result["response"] = {"path": dest}
        else:
            result["msg"] = "STIG scan result file will be downloaded."
        return

    if dest:
        dest_dir = os.path.dirname(os.path.abspath(dest))
        if not os.path.isdir(dest_dir):
            os.makedirs(dest_dir)
        stigs_api.api_client.configuration.download_directory = dest_dir

    resp = download_stig_scan_result(module, stigs_api)

    data = resp.data
    if isinstance(data, dict):
        downloaded_path = data.get("path")
    else:
        downloaded_path = getattr(data, "path", None)

    if not downloaded_path:
        module.fail_json(
            msg="Failed to determine the downloaded STIG scan result file path",
            **result,
        )

    downloaded_path = str(downloaded_path)
    if dest and os.path.abspath(downloaded_path) != os.path.abspath(dest):
        shutil.move(downloaded_path, dest)
        downloaded_path = dest

    result["response"] = {"path": downloaded_path}


def run_module():
    module = BaseInfoModule(
        argument_spec=get_module_spec(),
        supports_check_mode=True,
        skip_info_args=True,
    )
    remove_param_with_none_value(module.params)
    result = {"changed": False, "failed": False, "response": None}
    stigs_api = get_stigs_api_instance(module)
    download_stig_scan_result_file(module, stigs_api, result)
    module.exit_json(**result)


def main():
    run_module()


if __name__ == "__main__":
    main()
