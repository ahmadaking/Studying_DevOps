[DOCUMANTATION Persistent Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/)

This document describes _persistent volumes_ in Kubernetes. Familiarity with [volumes](https://kubernetes.io/docs/concepts/storage/volumes/), [StorageClasses](https://kubernetes.io/docs/concepts/storage/storage-classes/) and [VolumeAttributesClasses](https://kubernetes.io/docs/concepts/storage/volume-attributes-classes/) is suggested.

## 1. Introduction[](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#introduction)

Managing storage is a distinct problem from managing compute instances. The PersistentVolume subsystem provides an API for users and administrators that abstracts details of how storage is provided from how it is consumed. To do this, we introduce two new API resources: `PersistentVolume` and `PersistentVolumeClaim`.

A _**`PersistentVolume`**_ (PV): 
- is a **piece of storage** in the cluster that has been provisioned by an **administrator** or **dynamically provisioned** using [Storage Classes](https://kubernetes.io/docs/concepts/storage/storage-classes/). 
- It **is a resource in the cluster** just like a node is a cluster resource. 
- PVs **are volume plugins** like Volumes, but have a lifecycle independent of any individual Pod that uses the PV. 
- This API object captures the details of the implementation of the storage, be that NFS, iSCSI, or a cloud-provider-specific storage system.

A _**`PersistentVolumeClaim`**_ (PVC):
- is a **request** for storage by a user. 
- It is similar to a Pod. 
- Pods consume node resources and **PVCs consume PV resources**. 
- Pods can request specific levels of resources (CPU and Memory). 
- Claims can request specific size and access modes (e.g., they can be mounted ReadWriteOnce, ReadOnlyMany, ReadWriteMany, or ReadWriteOncePod, see [AccessModes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#access-modes)).

While `PersistentVolumeClaims` allow a user to consume abstract storage resources, it is common that users need `PersistentVolumes` with varying properties, such as performance, for different problems. 
Cluster administrators need to be able to offer a variety of `PersistentVolumes` that differ in more ways than size and access modes, without exposing users to the details of how those volumes are implemented. For these needs, there is the _**`StorageClass`**_ resource.

See the [detailed walkthrough with working examples](https://kubernetes.io/docs/tutorials/configuration/configure-persistent-volume-storage/).

## 2. Lifecycle of a volume and claim [Source](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#lifecycle-of-a-volume-and-claim)

See: ![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Kubernetes Storage - Full in Arabic#3. أنواع الـ Volumes بالتفصيل|Volumes Types]]

- PVs are **resources** in the cluster. 
- PVCs are **requests** for those resources and also act as claim checks to the resource ==تعمل بمثابة مؤشرات للتحقق من استحقاق المورد.==. 

The interaction between PVs and PVCs follows this lifecycle:

### 2.1 Provisioning[Source](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#provisioning)
See: ![[Studying_DevOps/k8s/Phase 1 K8s/AhmadSamir/Storage in K8s/Termenologies#2. Provisioning|Termenologies]]
There are two ways PVs may be provisioned: **statically** or **dynamically**.

#### 2.1.1 Static[](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#static)

A **cluster administrator** creates a number of PVs. 
They carry the details of the real storage, which is available for use by cluster users. 
They exist in the Kubernetes API and are available for consumption.

#### 2.1.2 Dynamic[](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#dynamic)

- When none of the static PVs the administrator created match a user's `PersistentVolumeClaim`, the cluster may try to dynamically provision a volume specially for the PVC. 
- This provisioning is based on `StorageClasses`: the PVC must request a [storage class](https://kubernetes.io/docs/concepts/storage/storage-classes/) and the **administrator must have created and configured that class** for dynamic provisioning to occur. 
- Claims that request the class `""` effectively disable dynamic provisioning for themselves.

- To enable dynamic storage provisioning based on storage class, the **cluster administrator needs to enable** the **`DefaultStorageClass`** [admission controller](https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/#defaultstorageclass) on the API server. 
- This can be done, for example, by ensuring that `DefaultStorageClass` is among the comma-delimited, ordered list of values for the `--enable-admission-plugins` flag of the API server component. For more information on API server command-line flags, check [kube-apiserver](https://kubernetes.io/docs/reference/command-line-tools-reference/kube-apiserver/) documentation.

### 2.2 Binding==الربط==[](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#binding)

- A user creates, or in the case of dynamic provisioning, has already created, a `PersistentVolumeClaim` with a specific amount of storage requested and with certain access modes. 
- A **control loop** in the **control plane** watches for new PVCs, finds a matching PV (if possible), and binds them together. 
- If a `PV` was **dynamically provisioned** for a new `PVC`, the **loop will always bind that** `PV` to the `PVC`. Otherwise, the user will always get at least what they asked for, but the volume may be in excess of what was requested. 
- Once bound, `PersistentVolumeClaim` binds are exclusive ==حصرية==, regardless of how they were bound. 
- A `PVC` to `PV` binding is a **one-to-one mapping**, using a `ClaimRef` which is a bi-directional binding between the `PersistentVolume` and the `PersistentVolumeClaim`.

- Claims will remain unbound indefinitely **if** a matching volume does not exist. 
- Claims will be bound as matching volumes become available. For example, a cluster provisioned with many 50Gi `PVs` would not match a `PVC` requesting 100Gi. The PVC can be bound when a 100Gi PV is added to the cluster.

### 2.3 Using[](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#using)

- **Pods use claims as volumes**. 
- The cluster inspects the claim to find the bound volume and mounts that volume for a Pod. 
- For volumes that support **multiple access modes**, the user specifies which mode is desired when using their claim as a volume in a Pod.

- Once a user has a claim and that claim is bound, the bound `PV` **belongs to the user for as long as they need it**. 
- Users schedule Pods and access their claimed `PVs` by including a `persistentVolumeClaim` section in a Pod's `volumes` block. See [Claims As Volumes](https://kubernetes.io/docs/concepts/storage/persistent-volumes/#claims-as-volumes) for more details on this.

### 2.4 Storage Object in Use Protection

### 2.5 Reclaiming

### 2.6 PersistentVolume deletion protection finalizer

### 2.7 Reserving a PersistentVolume

### 2.8 Expanding Persistent Volumes Claims


## 3. Types of Persistent Volumes

PersistentVolume types are implemented as plugins. Kubernetes currently supports the following plugins:
- [`csi`](https://kubernetes.io/docs/concepts/storage/volumes/#csi) - Container Storage Interface (CSI)
- [`fc`](https://kubernetes.io/docs/concepts/storage/volumes/#fc) - Fibre Channel (FC) storage
- [`hostPath`](https://kubernetes.io/docs/concepts/storage/volumes/#hostpath) - HostPath volume (for single node testing only; WILL NOT WORK in a multi-node cluster; consider using `local` volume instead)
- [`iscsi`](https://kubernetes.io/docs/concepts/storage/volumes/#iscsi) - iSCSI (SCSI over IP) storage
- [`local`](https://kubernetes.io/docs/concepts/storage/volumes/#local) - local storage devices mounted on nodes.
- [`nfs`](https://kubernetes.io/docs/concepts/storage/volumes/#nfs) - Network File System (NFS) storage

The following types of PersistentVolume are **deprecated** but still available. If you are using these volume types except for `flexVolume`, `cephfs` and `rbd`, please install corresponding CSI drivers.

- [`awsElasticBlockStore`](https://kubernetes.io/docs/concepts/storage/volumes/#awselasticblockstore) - AWS Elastic Block Store (EBS) (**migration on by default** starting v1.23)
- [`azureDisk`](https://kubernetes.io/docs/concepts/storage/volumes/#azuredisk) - Azure Disk (**migration on by default** starting v1.23)
- [`azureFile`](https://kubernetes.io/docs/concepts/storage/volumes/#azurefile) - Azure File (**migration on by default** starting v1.24)
- [`cinder`](https://kubernetes.io/docs/concepts/storage/volumes/#cinder) - Cinder (OpenStack block storage) (**migration on by default** starting v1.21)
- [`flexVolume`](https://kubernetes.io/docs/concepts/storage/volumes/#flexvolume) - FlexVolume (**deprecated** starting v1.23, no migration plan and no plan to remove support)
- [`gcePersistentDisk`](https://kubernetes.io/docs/concepts/storage/volumes/#gcePersistentDisk) - GCE Persistent Disk (**migration on by default** starting v1.23)
- [`portworxVolume`](https://kubernetes.io/docs/concepts/storage/volumes/#portworxvolume) - Portworx volume (**migration on by default** starting v1.31)
- [`vsphereVolume`](https://kubernetes.io/docs/concepts/storage/volumes/#vspherevolume) - vSphere VMDK volume (**migration on by default** starting v1.25)