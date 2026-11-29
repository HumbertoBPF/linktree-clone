# Linktree Clone application

This repository contains a FastAPI application intended to be a 
clone of the popular linktr.ee website. This was developed to practice some
concepts of software engineering (e.g., databases, 
computer networking, distributed systems, etc.). The development
process behind it is available on my Medium blog: 
https://medium.com/@humbertofilho_30158.

# Basic requirements

- Python 3.14 (recommended version)
- Database technology: MySQL
- The project is prepared to be hosted on AWS, but it can be adapted 
for other cloud providers

# Installation

After cloning the repository, install the dependencies via pip 
install:

```
pip install -r requirements.txt
```

Make sure to create a link_application database on MySQL:

```
CREATE DATABASE link_application;
```

Create a `.env` file under the project root with the following
variables:

```
RDS_USERNAME=
RDS_PASSWORD=
RDS_HOSTNAME=
RDS_PORT=
RDS_DB_NAME=
FRONT_END_ORIGIN=
ENVIRONMENT=
```

- `RDS_*` variables are the MySQL database connection credentials.
- `FRONT_END_ORIGIN` is the base URL of the front-end application 
that will call this FastAPI application. This is needed for CORS configuration.
- `ENVIRONMENT` is the application environment. When running it locally, 
you can set it to `dev`.

Run the application with:

```
uv run fastapi dev
```

# Client scripts

A Python client script covering the core endpoints is available under
the `client` folder.

# Integration tests

Integration tests were implemented with pytest. To run them, 
execute the following command on the project root:

```
pytest -n auto --cov 
```

It will split the test runs across your machine cores 
with pytest-xdist and generate a coverage report with pytest-cov.

# Deployment on AWS

This application is ready to be deployed on AWS via Elastic 
Beanstalk (application and monitoring) and CloudFormation 
(dashboard and alarms). Make sure you have an AWS account and
AWS CLI working and set up on your machine.

To deploy the application via Elastic Beanstalk, install the 
`eb cli` and run:

```
eb create --database
```

To deploy the CloudWatch dashboards and alerts, run:

```
aws cloudformation create-stack --stack-name link-application --template-body file://{path-to-yaml-template} --parameters ParameterKey=NotificationEmail,ParameterValue={notification-email-parameter-value}
```

The CloudFormation template file is placed under the 
`cloudformation/observability` folder.
