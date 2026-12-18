# Odoo-accounting_Invoice-customized
Customizing invoice/accoounting in odoo17
## Setting up the environment
### step 1
create a user on your postgres database and upgrade the user to supper user
### step 2
after ensuring that Pycharm,postgres and git are downloaded and well configured on your pc clone the Odoo17 code onto your working directory using this link :git clone https://www.github.com/odoo/odoo --depth 1 --branch 17.0 --single-branch odoo17
### step 3
oped the directory "Odoo17" , create and activate the virtual environment
### step 4
install the requirements by running the command below on the terminal:
pip install -r requirements.txt
### step 5
create the configuration file
update the db_password, which is the password you specified for the database user Odoo17 in the previous stage.
Also, replace the addons_path value using the real path to the Odoo17 addons directory.  You may accomplish this by pressing Ctrl + Shift + C in the addons directory. You will then be given the path to the current directory. Replace it in the addons_path.
### step 6
Add python interpreter
### step 7
Add Project configuration in Pycharm
### step 7
Test Run Odoo 17 by click the run button or running the command below on the terminal:
./odoo-bin -c conf/odoo.conf
