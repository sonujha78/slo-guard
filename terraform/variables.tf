variable "cluster_name" {
  type    = string
  default = "slo-guard"
}

variable "namespaces" {
  type    = list(string)
  default = ["dev", "staging", "prod", "monitoring", "argocd"]
}
