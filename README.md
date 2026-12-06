# Terraform IaC + CI/CD Project
This project implements a secure web application (Option 1). Terraform is used to automatically define Docker containers for the Flask application and the Nginx reverse proxy and connect them together with a Docker network. The app itself provides an endpoint (`/health`) for checking one's blood pressure. A GitHub Actions workflow is also used to automate CI/CD checks for this project, ensuring that the infrastructure can be properly built and utilized.

# Setup
After cloning the repo, use Terraform to create all necessary infrastructure:
```bash
terraform init
terraform plan
terraform apply
```

# Testing
Try out the web app with a quick request:
```bash
curl "http://localhost:8080/health?sys=121&dia=72"
```

# Cleanup
After you're done, use Terraform to clean up:
```bash
terraform destroy
```
