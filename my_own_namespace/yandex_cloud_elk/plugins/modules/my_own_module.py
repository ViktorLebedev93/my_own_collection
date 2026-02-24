#!/usr/bin/python

# Copyright: (c) 2024, Viktor <viktor@example.com>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module

short_description: Creates a file with specified content

version_added: "1.0.0"

description:
    - This module creates a text file on the remote host at the specified path with the given content.

options:
    path:
        description:
            - The full path of the file to create on the remote host.
        required: true
        type: str
    content:
        description:
            - The content to write to the file.
        required: true
        type: str

author:
    - Viktor (@viktor)
'''

EXAMPLES = r'''
- name: Create a file with content
  my_own_module:
    path: /tmp/test.txt
    content: "Hello, World!"
'''

RETURN = r'''
path:
    description: Path to the file that was created/modified.
    type: str
    returned: always
message:
    description: Status message.
    type: str
    returned: always
'''

import os
from ansible.module_utils.basic import AnsibleModule

def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    result = dict(
        changed=False,
        path='',
        message=''
    )

    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']
    result['path'] = path

    # Проверяем существует ли файл и совпадает ли содержимое
    file_exists = os.path.exists(path)
    current_content = None
    
    if file_exists:
        try:
            with open(path, 'r') as f:
                current_content = f.read()
        except Exception as e:
            module.fail_json(msg=f"Failed to read existing file {path}: {str(e)}")
    
    # Определяем, нужно ли вносить изменения
    if not file_exists or current_content != content:
        result['changed'] = True
        result['message'] = 'file recorder'
    else:
        result['message'] = 'file exists'
    
    # В check mode не вносим реальные изменения
    if module.check_mode:
        module.exit_json(**result)
    
    # Вносим изменения если нужно
    if result['changed']:
        try:
            # Создаем директорию если нужно
            directory = os.path.dirname(path)
            if directory and not os.path.exists(directory):
                os.makedirs(directory, exist_ok=True)
            
            # Записываем файл
            with open(path, 'w') as f:
                f.write(content)
        except Exception as e:
            module.fail_json(msg=f"Failed to write file {path}: {str(e)}")

    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()
