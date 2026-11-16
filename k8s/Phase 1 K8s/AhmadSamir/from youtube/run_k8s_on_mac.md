```javascript
open -a Docker

minikube start --driver=docker
minikube status
kubectl get nodes
kubectl get pods -A

grep -qF 'source <(minikube completion zsh)' ~/.zshrc || \
  echo 'source <(minikube completion zsh)' >> ~/.zshrc

source ~/.zshrc
```

You can also use a shorthand alias for `kubectl` that also works with completion:
```bash
alias k=kubectl
complete -o default -F __start_kubectl k
```
For all terminals:

```bash
# kubectl alias
alias k=kubectl

# kubectl completion
source <(kubectl completion zsh)

# Enable completion for the k alias
compdef k=kubectl


grep -qF 'alias k=kubectl' ~/.zshrc || \
  echo 'alias k=kubectl' >> ~/.zshrc

grep -qF 'source <(kubectl completion zsh)' ~/.zshrc || \
  echo 'source <(kubectl completion zsh)' >> ~/.zshrc

grep -qF 'compdef k=kubectl' ~/.zshrc || \
  echo 'compdef k=kubectl' >> ~/.zshrc

source ~/.zshrc
```
