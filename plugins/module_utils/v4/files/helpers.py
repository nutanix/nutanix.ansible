# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_ransomware_config(module, api_instance, ext_id, file_server_ext_id):
    """
    This method will return ransomware config info using its ext_id.
    Args:
        module: Ansible module
        api_instance: RansomwareConfigsApi instance from ntnx_files_py_client sdk
        ext_id (str): ransomware config external ID
        file_server_ext_id (str): file server external ID
    return:
        info (object): ransomware config info
    """
    try:
        return api_instance.get_ransomware_config_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching ransomware config info using ext_id",
        )
