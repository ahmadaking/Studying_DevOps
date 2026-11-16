- static nodes are stored in one single directory and `kublet` keep monitor this dir
- `schedular` in control plan scheduale non-named pods, there are another schedular for manual/named pods , so even if `schedular`  is down and we specified a node on pod yaml file , pod will be provision and be in `run` state else, will be `penind` state
- 
- 
- 
- 
![[Screenshot 2026-10-18 at 8.21.26 PM.png]]