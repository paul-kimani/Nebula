#!/usr/bin/python
# -*- coding: utf-8 -*-
import os
import pymysql
pymysql.install_as_MySQLdb()
from dotenv import load_dotenv
from flask import Flask, render_template, flash, redirect, url_for, session, request, logging
from passlib.hash import sha256_crypt
from flask_mysqldb import MySQL
from functools import wraps

from sqlhelpers import *
from forms import *
import time


load_dotenv()

app = Flask(__name__)

app.config['MYSQL_HOST'] = os.getenv('DB_HOST')
app.config['MYSQL_USER'] = os.getenv('DB_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('DB_PASSWORD')
app.config['MYSQL_DB'] = os.getenv('DB_NAME')
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

mysql = MySQL(app)

def log_in_user(username):
    pass


@app.route("/register", methods= ['GET', 'POST'])
def register():
    form = RegisterForm(request.form)
    users = Table("users", "name", "email", "username", "password")
    
    if request.method == 'POST' and form.validate():
        username = form.username.data
        email = form.email.data
        name = form.name.data
        
        if isnewuser(username): #check if new user
            password = sha256_crypt.encrypt(form.password.data)
            users.insert(name, email, username, password)
            log_in_user(username)
            return redirect(url_for('dashboard'))
        else:
            flash('user already exists', 'danger')
            return redirect(url_for('register'))
    
    return render_template('register.html', form=form)
    
@app.route("/dashboard")
def dashboard():
    return render_template('dashboard.html')


@app.route("/")
def index():
    users = Table("users", "name", "email", "username", "password")
    return render_template('index.html')

if __name__ == '__main__':
    app.secret_key = 'secret123'
    app.run(debug = True)


