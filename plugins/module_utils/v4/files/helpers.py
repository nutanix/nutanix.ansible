# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_partner_server(module, api_instance, ext_id, file_server_ext_id):
    """
    This method will return partner server info using its ext_id.
    Args:
        module: Ansible module
        api_instance: PartnerServersApi instance from ntnx_files_py_client sdk
        ext_id (str): partner server external ID
        file_server_ext_id (str): external ID of the parent file server
    return:
        info (object): partner server info
    """
    try:
        return api_instance.get_partner_server_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching partner server info using ext_id",
        )
