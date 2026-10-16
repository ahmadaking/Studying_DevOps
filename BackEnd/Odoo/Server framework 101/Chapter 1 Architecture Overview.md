[Chapter 1: Architecture Overview](https://www.odoo.com/documentation/18.0/developer/tutorials/server_framework_101/01_architecture.html#chapter-1-architecture-overview "Permalink to this headline")

- Everything in Odoo starts and ends with modules.
- Terminology: developers group their business features in Odoo _modules_. The main user-facing modules are flagged and exposed as _Apps_, but a majority of the modules aren’t Apps. _Modules_ may also be referred to as _addons_ and the directories where the Odoo server finds them form the `addons_path`.

### Composition of a module[](https://www.odoo.com/documentation/18.0/developer/tutorials/server_framework_101/01_architecture.html#composition-of-a-module "Permalink to this headline")

An Odoo module **can** contain a number of elements:

[Business objects](https://www.odoo.com/documentation/18.0/developer/reference/backend/orm.html#reference-orm)

A business object (e.g. an invoice) is declared as a Python class. The fields defined in these classes are automatically mapped to database columns thanks to the ORM layer.

[Object views](https://www.odoo.com/documentation/18.0/developer/reference/user_interface/view_architectures.html)

Define UI display

[Data files](https://www.odoo.com/documentation/18.0/developer/reference/backend/data.html#reference-data)

XML or CSV files declaring the model data:

- [views](https://www.odoo.com/documentation/18.0/developer/reference/user_interface/view_architectures.html) or [reports](https://www.odoo.com/documentation/18.0/developer/reference/backend/reports.html#reference-reports),
    
- configuration data (modules parametrization, [security rules](https://www.odoo.com/documentation/18.0/developer/reference/backend/security.html#reference-security)),
    
- demonstration data
    
- and more
    

[Web controllers](https://www.odoo.com/documentation/18.0/developer/reference/backend/http.html#reference-controllers)

Handle requests from web browsers

Static web data

Images, CSS or JavaScript files used by the web interface or website

None of these elements are mandatory. Some modules may only add data files (e.g. country-specific accounting configuration), while others may only add business objects. During this training, we will create business objects, object views and data files.

### Module structure[](https://www.odoo.com/documentation/18.0/developer/tutorials/server_framework_101/01_architecture.html#module-structure "Permalink to this headline")

Each module is a directory within a _module directory_. Module directories are specified by using the [`--addons-path`](https://www.odoo.com/documentation/18.0/developer/reference/cli.html#cmdoption-odoo-bin-addons-path) option.

An Odoo module is declared by its [manifest](https://www.odoo.com/documentation/18.0/developer/reference/backend/module.html#reference-module-manifest).

When an Odoo module includes business objects (i.e. Python files), they are organized as a [Python package](https://docs.python.org/3/tutorial/modules.html#packages) with a `__init__.py` file. This file contains import instructions for various Python files in the module.

Here is a simplified module directory:

```
module
├── models
│   ├── *.py
│   └── __init__.py
├── data
│   └── *.xml
├── __init__.py
└── __manifest__.py
```