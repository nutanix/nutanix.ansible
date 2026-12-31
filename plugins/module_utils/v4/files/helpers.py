# Copyright: (c) 2027, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception  # noqa: E402


def get_infected_file(module, api_instance, ext_id, file_server_ext_id):
    """
    This method will return infected file info using its external ID.
    Args:
        module: Ansible module
        api_instance: InfectedFilesApi instance from ntnx_files_py_client sdk
        ext_id (str): infected file external ID
        file_server_ext_id (str): file server external ID
    return:
        info (object): infected file info
    """
    try:
        return api_instance.get_infected_file_by_id(
            fileServerExtId=file_server_ext_id, extId=ext_id
        ).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching infected file info using ext_id",
        )
