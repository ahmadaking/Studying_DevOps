**Operating System Design Goals**

1. **Abstraction** — Build abstractions that make the system convenient and easy to use. Abstraction is fundamental to computer science, enabling complex programs to be divided into understandable pieces and allowing developers to work at higher levels without worrying about lower-level details.
    
2. **High Performance / Minimal Overhead** — Provide virtualization and OS features without excessive cost. Overheads appear as extra time (more instructions) and extra space (memory or disk). The aim is to minimize one or both where possible, while recognizing that perfection is not always attainable.
    
3. **Protection and Isolation** — Protect applications from one another and protect the OS from applications. Isolating processes is central to preventing malicious or accidental bad behavior in one program from harming others or the OS itself.
    

4. **Reliability / Non-Stop Operation** — The OS must run continuously; when it fails, all applications fail too. As OSes grow increasingly complex (millions of lines of code), achieving high reliability remains a major challenge and active research area.
    
5. **Energy-Efficiency** — Important in an increasingly green world.
    
6. **Security** — An extension of protection, critical for defending against malicious applications, especially in highly networked environments.
    
7. **Mobility** — Increasingly important as OSes run on smaller and smaller devices.
    
8. **Context-Dependent Implementation** — Depending on how the system is used, the OS will have different goals and may be implemented differently. However, many core principles for building an OS remain useful across a wide range of devices.