terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 4.2"
    }
  }
}

provider "docker" {}

resource "docker_network" "backend" {
  name   = "backend"
  driver = "bridge"
}

resource "docker_image" "flask" {
  name = "my-web-app:latest"

  build {
    context    = path.module
    dockerfile = "Dockerfile"
  }

  triggers = {
    server       = filesha256("${path.module}/server.py")
    requirements = filesha256("${path.module}/requirements.txt")
    dockerfile   = filesha256("${path.module}/Dockerfile")
  }
}

resource "docker_image" "nginx" {
  name = "nginx:alpine"
}

resource "docker_container" "flask" {
  name  = "my-web-app"
  image = docker_image.flask.image_id

  networks_advanced {
    name = docker_network.backend.name
  }
}

resource "docker_container" "nginx" {
  name  = "nginx"
  image = docker_image.nginx.image_id

  networks_advanced {
    name = docker_network.backend.name
  }

  ports {
    internal = 80
    external = 8080
    ip       = "127.0.0.1"
  }

  volumes {
    host_path      = abspath("${path.module}/nginx.conf")
    container_path = "/etc/nginx/conf.d/default.conf"
    read_only      = true
  }

  depends_on = [docker_container.flask]
}
