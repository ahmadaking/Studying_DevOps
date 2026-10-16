![[Studying_DevOps/Operating Systems - Three Easy Pieces/Virtualization/Ch4 Processes/OSTEP-ch4 - The Abstraction- The Process.pdf|OSTEP-ch4 - The Abstraction- The Process]]

> [!qoute] 
> To implement virtualization of the CPU, and to implement it well, the OS will need both some **low-level machinery** and some **high-level intelligence**. 
> We call the **low-level machinery** **mechanisms**; mechanisms are low-level methods or protocols that *implement* a needed piece of functionality.
> On top of these mechanisms resides some of the **intelligence** in the OS, in the form of **policies**.
> **Policies** are algorithms for making some kind of decision within the OS. 

**machine state**
> **الحالة الحالية للـCPU والـProcess في لحظة معينة، أي المعلومات التي يحتاجها الـCPU لكي يعرف أين وصل في تنفيذ البرنامج وماذا يفعل بعد ذلك.**

أهم مكونات الـMachine State:

```
Machine State
├── Program Counter (PC)
│   └── عنوان التعليمة التالية
│
├── Registers
│   └── القيم التي يستخدمها الـCPU حاليًا
│
├── Stack Pointer (SP)
│   └── مكان الـStack الحالي
│
├── General-purpose registers
│   └── بيانات مؤقتة ونتائج العمليات
│
└── Memory / Address Space
    └── Code + Data + Heap + Stack
```

### مثال

لو البرنامج ينفذ:

```
x = x + 1;
```

فالـCPU في لحظة معينة لديه حالة مثل:

```
PC  → عنوان التعليمة الحالية/التالية
R1  → قيمة x
SP  → مكان الـStack
...
Memory:
    x = 10
```

بعد تنفيذ التعليمة تتغير الحالة:

```
R1  → 11
Memory:
    x = 11
PC  → التعليمة التالية
```

### لماذا Machine State مهم في OSTEP؟

لأنه مرتبط مباشرةً بـ **Context Switch**.

عندما يوقف الـOS Process مؤقتًا، يحتاج أن يحفظ **Machine State** الخاص به:

```
Process A
Machine State
     ↓
   SAVE
     ↓
  Memory / Kernel
     ↓
   RESTORE
     ↓
Process B
Machine State
```

ثم عندما يعود Process A، يستعيد الـOS حالته ويكمل **من النقطة التي توقف عندها تقريبًا**.

**إذن احفظها كالتالي:**

> **Machine State = كل المعلومات التي تصف حالة تنفيذ الـCPU للبرنامج في لحظة معينة.**

وأهم شيء فيها عند دراسة الـProcesses: **Registers + Program Counter + Stack Pointer + الذاكرة المرتبطة بالـProcess**.

