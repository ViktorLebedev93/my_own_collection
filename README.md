# Домашнее задание к занятию "08.06 Создание собственных modules" - Лебедев В.В. FOPS-33

---
## Подготовка к выполнению

<details><summary></summary>

1. Создайте пустой публичных репозиторий в любом своём проекте: `my_own_collection`
2. Скачайте репозиторий ansible: `git clone https://github.com/ansible/ansible.git` по любому удобному вам пути
3. Зайдите в директорию ansible: `cd ansible`
4. Создайте виртуальное окружение: `python3 -m venv venv`
5. Активируйте виртуальное окружение: `. venv/bin/activate`. Дальнейшие действия производятся только в виртуальном окружении
6. Установите зависимости `pip install -r requirements.txt`
7. Запустить настройку окружения `. hacking/env-setup`
8. Если все шаги прошли успешно - выйти из виртуального окружения `deactivate`
9. Ваше окружение настроено, для того чтобы запустить его, нужно находиться в директории `ansible` и выполнить конструкцию `. venv/bin/activate && . hacking/env-setup`

</details>

## Основная часть

Наша цель - написать собственный module, который мы можем использовать в своей role, через playbook. Всё это должно быть собрано в виде collection и отправлено в наш репозиторий.

### Molecule

##### 1. В виртуальном окружении создать новый `my_own_module.py` файл.

##### 2. Наполнить его содержимым.

##### 3. Заполните файл в соответствии с требованиями ansible так, чтобы он выполнял основную задачу: module должен создавать текстовый файл на удалённом хосте по пути, определённом в параметре `path`, с содержимым, определённым в параметре `content`.

##### 4. Проверьте module на исполняемость локально.

<details><summary></summary>

```
(venv) viktor@sfithw02:~/ansible$ python -m ansible.modules.my_own_module payload.json

{"changed": true, "path": "/tmp/test_file.txt", "message": "file recorder", "uid": 1000, "gid": 1000, "owner": "viktor", "group": "viktor", "mode": "0664", "state": "file", "size": 34, "invocaule_args": {"path": "/tmp/test_file.txt", "content": "Hello, World! This is a test file."}}}
(venv) viktor@sfithw02:~/ansible$ cat /tmp/test_file.txt
Hello, World! This is a test file.python -m ansible.modules.my_own_module payload.jsonmodules.my_own_module payload.json

{"changed": false, "path": "/tmp/test_file.txt", "message": "file exists", "uid": 1000, "gid": 1000, "owner": "viktor", "group": "viktor", "mode": "0664", "state": "file", "size": 34, "invocatle_args": {"path": "/tmp/test_file.txt", "content": "Hello, World! This is a test file."}}}

```

</details>

##### 5. Напишите single task playbook и используйте module в нём.

##### 6. Проверьте через playbook на идемпотентность.

<details><summary></summary>

```
(venv) viktor@sfithw02:~/ansible$ ansible-playbook site.yml
[WARNING]: You are running the development version of Ansible. You should only run Ansible from "devel" if you are modifying the Ansible engine, or trying out features under development. This is a rapidly changing source of code and can become unstable at any point.
[WARNING]: No inventory was parsed, only implicit localhost is available
[WARNING]: provided hosts list is empty, only localhost is available. Note that the implicit localhost does not match 'all'

PLAY [Test my_own_module] **********************************************************************************************************************************************************************

TASK [Create test file] ************************************************************************************************************************************************************************
changed: [localhost]

TASK [Show result] *****************************************************************************************************************************************************************************
ok: [localhost] => {
    "result": {
        "changed": true,
        "failed": false,
        "gid": 1000,
        "group": "viktor",
        "message": "file recorder",
        "mode": "0664",
        "owner": "viktor",
        "path": "/tmp/ansible_test.txt",
        "size": 39,
        "state": "file",
        "uid": 1000
    }
}

TASK [Show status message] *********************************************************************************************************************************************************************
ok: [localhost] => {
    "msg": "STATUS: file recorder"
}

PLAY RECAP *************************************************************************************************************************************************************************************
localhost                  : ok=3    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

(venv) viktor@sfithw02:~/ansible$ ansible-playbook site.yml
[WARNING]: You are running the development version of Ansible. You should only run Ansible from "devel" if you are modifying the Ansible engine, or trying out features under development. This is a rapidly changing source of code and can become unstable at any point.
[WARNING]: No inventory was parsed, only implicit localhost is available
[WARNING]: provided hosts list is empty, only localhost is available. Note that the implicit localhost does not match 'all'

PLAY [Test my_own_module] **********************************************************************************************************************************************************************

TASK [Create test file] ************************************************************************************************************************************************************************
ok: [localhost]

TASK [Show result] *****************************************************************************************************************************************************************************
ok: [localhost] => {
    "result": {
        "changed": false,
        "failed": false,
        "gid": 1000,
        "group": "viktor",
        "message": "file exists",
        "mode": "0664",
        "owner": "viktor",
        "path": "/tmp/ansible_test.txt",
        "size": 39,
        "state": "file",
        "uid": 1000
    }
}

TASK [Show status message] *********************************************************************************************************************************************************************
ok: [localhost] => {
    "msg": "STATUS: file exists"
}

PLAY RECAP *************************************************************************************************************************************************************************************
localhost                  : ok=3    changed=0    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

```

</details>

##### 7. Выйдите из виртуального окружения.

##### 8. Инициализируйте новую collection: `ansible-galaxy collection init my_own_namespace.yandex_cloud_elk`.

##### 9. В данную collection перенесите свой module в соответствующую директорию.

<details><summary></summary>

```

viktor@sfithw02:~/my_own_collection$ mkdir -p my_own_namespace/yandex_cloud_elk/plugins/modules/
viktor@sfithw02:~/my_own_collection$ cp ~/ansible/lib/ansible/modules/my_own_module.py ~/my_own_collection/my_own_namespace/yandex_cloud_elk/plugins/modules/
viktor@sfithw02:~/my_own_collection$ ls -la my_own_namespace/yandex_cloud_elk/plugins/modules/
total 12
drwxrwxr-x 2 viktor viktor 4096 Feb 24 16:58 .
drwxrwxr-x 3 viktor viktor 4096 Feb 24 16:58 ..
-rw-rw-r-- 1 viktor viktor 3110 Feb 24 16:58 my_own_module.py
```

</details>

##### 10. Single task playbook преобразуйте в single task role и перенесите в collection. У role должны быть default всех параметров module.

##### 11. Создайте playbook для использования этой role.

<details><summary></summary>

```
---
- name: Test file_creator role
  hosts: localhost
  connection: local
  gather_facts: yes

  roles:
    - role: file_creator
      vars:
        file_path: /tmp/role_test_file.txt
        file_content: "This file was created by the file_creator role from collection"

```

</details>

##### 12. Заполните всю документацию по collection, выложите в свой репозиторий, поставьте тег `1.0.0` на этот коммит.

[my_own_collection v.1.0.0](https://github.com/ViktorLebedev93/my_own_collection/releases/tag/1.0.0) 

##### 13. Создайте .tar.gz этой collection: `ansible-galaxy collection build` в корневой директории collection.

<details><summary></summary>

```
viktor@sfithw02:~/my_own_collection/my_own_namespace/yandex_cloud_elk$ ansible-galaxy collection build
[WARNING]: You are running the development version of Ansible. You should only run Ansible from "devel" if you are modifying the Ansible engine, or trying out features under development. This is a rapidly changing source of code and can become unstable at any point.
Created collection for my_own_namespace.yandex_cloud_elk at /home/viktor/my_own_collection/my_own_namespace/yandex_cloud_elk/my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
viktor@sfithw02:~/my_own_collection/my_own_namespace/yandex_cloud_elk$ ls -la *.tar.gz
-rw-rw-r-- 1 viktor viktor 6220 Feb 24 17:14 my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz

```

</details>

##### 14. Создайте ещё одну директорию любого наименования, перенесите туда single task playbook и архив c collection.

##### 15. Установите collection из локального архива: `ansible-galaxy collection install <archivename>.tar.gz`.

<details><summary></summary>

```
viktor@sfithw02:~/test_installation$ ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
[WARNING]: You are running the development version of Ansible. You should only run Ansible from "devel" if you are modifying the Ansible engine, or trying out features under development. This is a rapidly changing source of code and can become unstable at any point.
Starting galaxy collection install process
Process install dependency map
Starting collection install process
Installing 'my_own_namespace.yandex_cloud_elk:1.0.0' to '/home/viktor/.ansible/collections/ansible_collections/my_own_namespace/yandex_cloud_elk'
my_own_namespace.yandex_cloud_elk:1.0.0 was installed successfully

```

</details>

##### 16. Запустите playbook, убедитесь, что он работает.

<details><summary></summary>

```
viktor@sfithw02:~/test_installation$ ansible-playbook playbook.yml
[WARNING]: You are running the development version of Ansible. You should only run Ansible from "devel" if you are modifying the Ansible engine, or trying out features under development. This is a rapidly changing source of code and can become unstable at any point.
[WARNING]: No inventory was parsed, only implicit localhost is available
[WARNING]: provided hosts list is empty, only localhost is available. Note that the implicit localhost does not match 'all'

PLAY [Test file_creator role] ******************************************************************************************************************************************************************

TASK [Gathering Facts] *************************************************************************************************************************************************************************
ok: [localhost]

TASK [my_own_namespace.yandex_cloud_elk.file_creator : Create file using custom module] ********************************************************************************************************
changed: [localhost]

TASK [my_own_namespace.yandex_cloud_elk.file_creator : Display module result] ******************************************************************************************************************
ok: [localhost] => {
    "module_result": {
        "changed": true,
        "failed": false,
        "gid": 1000,
        "group": "viktor",
        "message": "file recorder",
        "mode": "0664",
        "owner": "viktor",
        "path": "/tmp/role_test.txt",
        "size": 31,
        "state": "file",
        "uid": 1000
    }
}

TASK [my_own_namespace.yandex_cloud_elk.file_creator : Show status] ****************************************************************************************************************************
ok: [localhost] => {
    "msg": "File operation status: file recorder"
}

PLAY RECAP *************************************************************************************************************************************************************************************
localhost                  : ok=4    changed=1    unreachable=0    failed=0    skipped=0    rescued=0    ignored=0

viktor@sfithw02:~/test_installation$ cat /tmp/role_test.txt
Created by role from collectionviktor@sfithw02:~/test_installation$

```

</details>

##### 17. В ответ необходимо прислать ссылку на репозиторий с collection

[my_own_collection](https://github.com/ViktorLebedev93/my_own_collection) 