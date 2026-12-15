# Copyright: (c) 2026, Nutanix
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)

from __future__ import absolute_import, division, print_function

__metaclass__ = type

from ..utils import raise_api_exception


def get_project(module, api_instance, ext_id):
    """
    Get project by ext_id.
    Args:
        module: Ansible module
        api_instance: ProjectsApi instance from ntnx_multidomain_py_client sdk
        ext_id (str): External ID of the project
    Returns:
        project (object): Project data object
    """
    try:
        return api_instance.get_project_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching project using ext_id",
        )


def get_resource_group(module, api_instance, ext_id):
    """
    Get resource group by ext_id.
    Args:
        module: Ansible module
        api_instance (object): ResourceGroupsApi instance
        ext_id (str): External ID of the resource group
    Returns:
        resource_group (object): ResourceGroup data object
    """
    try:
        return api_instance.get_resource_group_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching resource group using ext_id",
        )


def get_content_repository(module, api_instance, ext_id):
    """
    Get content repository by ext_id.
    Args:
        module: Ansible module
        api_instance (object): ContentRepositoriesApi instance
        ext_id (str): External ID of the content repository
    Returns:
        content_repository (object): ContentRepository data object
    """
    try:
        return api_instance.get_content_repository_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching content repository using ext_id",
        )


def get_external_repository(module, api_instance, ext_id):
    """
    Get external repository by ext_id.
    Args:
        module: Ansible module
        api_instance (object): ExternalRepositoriesApi instance
        ext_id (str): External ID of the external repository
    Returns:
        external_repository (object): ExternalRepository data object
    """
    try:
        return api_instance.get_external_repository_by_id(extId=ext_id).data
    except Exception as e:
        raise_api_exception(
            module=module,
            exception=e,
            msg="Api Exception raised while fetching external repository using ext_id",
        )
