---
tags:
  - kubernetes
  - namespaces
  - configmap
created: 2026-09-22
---

# Namespace vs ConfigMap

>[!info] Core Idea
&gt; **Namespace = a house. ConfigMap = a notebook inside the house.**
&gt; One organizes *where things live*, the other stores *settings apps use*.

## Purpose

| | Namespace | ConfigMap |
|---|---|---|
| **Question it answers** | "Who owns this / which environment?" | "What settings does my app need?" |
| **Kind** | `Namespace` (cluster-scoped) | `ConfigMap` (namespaced) |
| **Contains** | Pods, Deployments, Services, ConfigMaps… | Key-value config data (URLs, ports, flags) |
| **Created** | Once per team/app/environment | As many as your apps need |

## When to Use Which

- **Namespace** → multiple teams sharing a cluster, dev/staging/prod environments, avoiding name conflicts
- **ConfigMap** → non-sensitive config your app reads at runtime (e.g. `database_url`), change config without rebuilding the image
- **Secret** → passwords/keys (never in ConfigMap — plain text!)

## Order of Operations

```bash
kubectl apply -f namespace.yaml    # 1. Build the house
kubectl apply -f configmap.yaml    # 2. Put the notebook inside
```

```yaml
# configmap.yaml — must reference the namespace
metadata:
  name: mysql-config
  namespace: my-namespace
```

## Namespace — "Where does my stuff live?"

**Purpose:** Group and isolate your Kubernetes resources (Pods, Deployments, Services, ConfigMaps…).

**It answers:** _"Which team/app/environment does this resource belong to?"_

**When to use it:**

- You have **multiple teams** sharing one cluster → give each team a namespace
- You have **multiple environments** (dev / staging / prod) → one namespace per environment
- You want **name conflicts to be impossible** → `my-app` can exist in both `team-a` and `team-b`
    

```yaml
apiVersion: v1
kind: Namespace
metadata:
  name: my-namespace     # just creates the "house"
```

> [!tip] Rule of thumb You create a namespace **once per team/app/environment**, not per resource. It's a container, not data.

---

## ConfigMap — "What settings does my app need?"

**Purpose:** Store **non-sensitive configuration data** as key-value pairs (URLs, ports, feature flags, file paths…) that your Pods read at runtime.

**It answers:** _"What configuration values should my application use?"_

**When to use it:**

- Your app needs to know a database address → `database_url: "mysql-service.database"`
- You want to **change config without rebuilding your container image**
- You have environment-specific settings (dev DB vs. prod DB)
    

```yaml
apiVersion: v1
kind: ConfigMap
metadata:
  name: mysql-config
  namespace: my-namespace   # lives INSIDE the namespace
data:
  database_url: "mysql-service.database"   # the actual data
```

> [!warning] Not for secrets! ConfigMap stores **plain text** — never put passwords or API keys here. Use **Secrets** for sensitive data (same idea, but encoded/encrypted).

---

## Why Your YAML Needed Both

```yaml
metadata:
  name: mysql-namespace-configmap
  namespace: my-namespace    # ← "put this notebook in THAT house"
```

A ConfigMap **must live inside a namespace** (it's a namespaced resource). So the workflow is always:

## Decision Guide

| Situation | Resource |
|---|---|
| Separate Team A from Team B | Namespace |
| dev/staging/prod in one cluster | Namespace |
| Store app config values | ConfigMap |
| Store passwords/tokens | Secret |
| Same resource name twice? | Yes — if in different namespaces |

>[!quote] One-sentence summary
&gt; **Namespace = who owns it. ConfigMap = what settings it uses.**

%% Connections %%
[[Studying_DevOps/k8s/Phase 1 K8s/Nana Course/7. Namespaces - Organizing Components|7. Namespaces - Organizing Components]]

