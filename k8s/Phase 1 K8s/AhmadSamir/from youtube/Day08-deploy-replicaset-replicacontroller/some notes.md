using ReplicaSet , any updates on deployment will make changes to all replica at once and this will make downtime on user service

instead use Deployment object to manage replica, which will manage traffics and no downtime.

