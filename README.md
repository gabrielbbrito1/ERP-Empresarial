## ERP de Gestão Empresarial

Sistema de **ERP de gestão empresarial** em duas partes:

- **Backend (API)**: construído com **Django** e **Django REST Framework**, já em desenvolvimento.
- **Frontend**: será desenvolvido em **React** (a fazer).
- **Deploy**: previsto para ambiente em **nuvem**. 

### Funcionalidades principais

- **Autenticação e usuários**
  - Usuário personalizado (`accounts.User`) com login por e-mail.
  - Autenticação via **JWT** usando `djangorestframework-simplejwt`.
  - Organização de usuários em grupos e permissões.

- **Gestão de empresas**
  - Cadastro de **empresas/empreendimentos** (`companies.Enterprise`) ligados a um usuário proprietário.
  - Cadastro de **colaboradores** (`companies.Employee`) vinculados à empresa.

- **Gestão de tarefas**
  - Modelo de **status de tarefas** (`companies.TaskStatus`) com codename.
  - Registro de **tarefas** (`companies.Task`) com título, descrição, datas, status, empresa e colaborador responsável.

### Stack e tecnologias

- **Backend**: Django 6, Django REST Framework
- **Autenticação**: JWT (SimpleJWT)
- **Banco de dados**: MySQL (`apierp`)
- **CORS**: `django-cors-headers` habilitado para consumo pelo frontend React.

### Frontend e deploy

- O **frontend** será feito em **React**
- O **deploy** está planejado para a **nuvem** (backend, frontend e banco).

### Como rodar o projeto (desenvolvimento)

1. Criar e ativar um ambiente virtual.
2. Instalar as dependências (ex.: `pip install -r requirements.txt`).
3. Configurar as credenciais do banco MySQL no `core/settings.py`.
4. Executar as migrações:
   ```bash
   python manage.py migrate
   ```
5. Rodar o servidor de desenvolvimento:
   ```bash
   python manage.py runserver
   ```


