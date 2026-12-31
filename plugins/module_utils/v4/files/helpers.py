# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_antivirus_server(module, api_instance, file_server_ext_id, ext_id):
    """
    This method will return antivirus server info using its ext_id.
    Args:
        module: Ansible module
        api_instance: AntivirusServersApi instance from ntnx_files_py_client sdk
        file_server_ext_id (str): file server external ID
        ext_id (str): antivirus server external ID
    return:
        info (object): antivirus server info
    """
    try:
        return api_instance.get_antivirus_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching antivirus server info using ext_id",
        )
