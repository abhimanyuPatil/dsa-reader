# Java Collections Framework

Start with Chapter 1 and work forward. Try the checkpoint before continuing. The method lists are references you can return to while coding.

## 1. Foundations — choosing how to store data

Imagine keeping the names of students who arrive for a class. A data structure organizes those names. An algorithm is a sequence of steps, such as visiting each name to count everyone present. The first design question is what you need to do with the names.

### From an array to a collection

An array stores a fixed number of slots. If you create an array for three student names, adding a fourth requires another array or a different structure. An `ArrayList` can grow as students arrive. Both let you retrieve the first name at index 0.

#### Differences Between Arrays and Collection

| Question | Array | ArrayList |
| --- | --- | --- |
| How do I create one? | `String[] names = new String[3];` creates three slots. | `ArrayList<String> names = new ArrayList<>();` creates an empty list. |
| How do I store the first name? | `names[0] = "Ravi";` | `names.add("Ravi");` |
| How do I read it? | `names[0]` | `names.get(0)` |
| What does the count tell me? | `names.length` counts all allocated slots. | `names.size()` counts the entries added so far. |
| How do I store whole numbers? | An `int[]` holds primitive integers. | An `ArrayList<Integer>` holds integer objects. Java can convert between `int` and `Integer` automatically. |

*Source: Typed page 1 through page 2.*

### A map of the Java interfaces

A framework is a ready-made architecture containing predefined classes and interfaces. The collection framework adds algorithms for working with collections of objects.

| Interface in the hierarchy | Types shown beneath it |
|---|---|
| `Iterable` | `Collection` |
| `Collection` | `List`, `Queue`, `Set` |
| `List` | `ArrayList`, `LinkedList`, `Vector` (`Stack` extends `Vector`) |
| `Queue` | `PriorityQueue`, `Deque` |
| `Deque` | `LinkedList`, `ArrayDeque` (labelled “Array Queue” in the diagram) |
| `Set` | `HashSet`, `LinkedHashSet`, `SortedSet` |
| `SortedSet` | `TreeSet` |

#### Which operation matters?

| Family | Question it helps answer | Example |
| --- | --- | --- |
| List | Which item is at this position? | Read the third arrival. |
| Queue | Which item should be processed next? | Serve the next student in line. |
| Set | Have I seen this item before? | Record each attendee once. |
| Map | What value belongs to this key? | Look up a student by ID. |

*Source: Handwritten pages 1–2, Typed page 4.*

An interface describes operations you can use. A class supplies an implementation. For example, List describes a sequence with numbered positions, and ArrayList is one way to store that sequence. The chapters ahead explore one family at a time.

### How the framework fits together

- Collection Framework is mainly classified into two types:

  - New Collection Framework (1.2 Version)

  - Legacy Collection Framework (1.0 Version)

- The classes that are present from the first version of Java are known as legacy classes (Stack, Vector, Dictionary, Hashtable, Properties)

- All these classes in Legacy Collection Framework are Thread-safe.

- Both New and Legacy Collection Framework are again sub classified into two types:

  - One-Dimensional Collection Framework.

  - Two-Dimensional Collection Framework.

- One-Dimensional Collection Framework stores the data in the form of values only whereas Two-Dimensional Collection Framework stores the data in terms of Key-Value Pairs.

- All predefined Classes and Interfaces of entire Collection Framework are available in a predefined package called “java.util”.

- The Interfaces in One-Dimensional Collection Framework are:

  - Iterable

  - Collection

  - List

  - Set

  - Queue

- The Interface in Two-Dimensional Collection Framework is:

  - Map

#### COLLECTION FRAMEWORK HIERARCHY

**Figure.** The one-dimensional hierarchy branches from Iterable through Collection into List, Queue and Set. The two-dimensional hierarchy has Map and the legacy Dictionary branch. The detailed branches appear on pages 6, 17, 20 and 25.

#### COLLECTION (1.2V):

- It is a Predefined Interface present in the “UTIL” package, and the fully qualified name of the Collection Interface is “java.util.Collection”

- Here, it doesn’t follow any order of elements and Collection interface will also allow duplicates and Null values.

- If you want to represent a group of individual objects as a single entity, then you should prefer Collection Interface.

- Collection Interface defines the most common methods which are applicable for any Collection Object.

- There is no concrete class which implements the Collection interface directly.

- Collection interface is introduced in Java version 1.2.

*Source: Typed page 3, Typed page 5.*

**Checkpoint.** Which would you choose for an attendance log where arrival order matters? Which would you choose for a list of distinct attendees?

## 2. Lists — keeping items in order

Suppose the arrivals are Ravi, Vijay, Ravi. A list remembers all three entries in order. Java counts positions from zero, so the item at index 1 is Vijay.

### Build your first ArrayList

`ArrayList` creates a dynamic array of objects and preserves insertion order. Since JDK 1.5, its element type can be expressed as a generic type parameter. Primitive values use wrapper types such as `Integer`.

```java
ArrayList<String> list1 = new ArrayList<String>();
ArrayList<Integer> list2 = new ArrayList<Integer>();

ArrayList<String> al = new ArrayList<String>();
al.add("Rohan");
al.add("Mohan");
al.add("Sohan");
System.out.println(al);
```

#### LIST (1.2V) :

- It is a Predefined Interface present in “java.util” Package and the fully qualified name of the List is “java.util.List”.

- List will allow duplicate values and null values.

- List will follow insertion order.

- List is introduced in Java version 1.2

- List has implementation classes like ArrayList, LinkedList, Vector and Stack.

#### Heirarchy:

Predefined Methods of List Interface All the methods of Collection Interface are available by default in List interface.

#### Along with those methods, List’s own implementation methods are:

**Figure.** List (1.2) → ArrayList (1.2), LinkedList (1.2), Vector (1.0). Vector → Stack (1.0).


- public void add(int, Object)

- public boolean addAll(int, Collection)

- public E remove(int index)

- public Object set(int, Object)

- public Object get(int)

- public int indexOf(Object)

- public int lastIndexOf (Object)

- public ListIterator listIterator()

- public Object clone()

- public List subList(int from-index, int to-index)

#### ARRAYLIST(1.2V):

- It is a predefined class present in the util package and the fully qualified name of ArrayList is “java.util.ArrayList”.


- ArrayList will allow duplicate elements as well as Null values.

- Insertion order is preserved in an ArrayList.

- Size of an Array is fixed but ArrayList is growable in nature.

- ArrayList internally follows a dynamic Array to perform operations like adding, removing, replacing elements etc.,

- The default capacity of an ArrayList is 10

- It will take more amount of time to perform manipulation operations.

- ArrayList is a non-Synchronized class.

#### Profile of ArrayList:

*Source: Handwritten pages 3–5, Typed page 6 through page 7, Typed page 7 through page 8.*

### Store objects and walk through a list

An ArrayList can also contain instances of a user-defined class.

```java
class Emp {
    int empId;
    String name;
    String address;

    Emp(int id, String n, String a) {
        empId = id;
        name = n;
        address = a;
    }
}

Emp e1 = new Emp(101, "Rohan", "LKO");
Emp e2 = new Emp(102, "Mohan", "KNP");
Emp e3 = new Emp(103, "Sohan", "STP");
ArrayList<Emp> employees = new ArrayList<Emp>();
employees.add(e1);
employees.add(e2);
employees.add(e3);
System.out.println(employees);
```

The three traversal options listed are a for loop, an enhanced for loop and an iterator. The indexed example visits Rohan, Mohan and Sohan in that order.

```java
for (int i = 0; i < al.size(); i++) {
    System.out.print(al.get(i));
    System.out.print(", ");
}
```

An `Iterator` moves forward. The three operations listed are `hasNext()`, `next()` and `remove()`.

`Collection` declares common operations such as `boolean add(E element)`, `boolean addAll(Collection c)` and `void clear()`. It extends `Iterable`. The abstract method `Iterator<T> iterator()` returns an iterator over elements of type `T`.

#### Cursors:

In Collection Framework, Cursor is used to iterate Objects, here we have three

#### Cursors, they are:

- Iterator (I) also known as Universal Cursor

- ListIterator (I) Cursor only used for List Objects

- Enumeration (I) Legacy Cursor used for Legacy Classes.

#### ITERATOR (1.2V):

- It is a Predefined Interface available in the “java.util.” package. It works as a Cursor.

- By using this, we can retrieve the values only in forward direction.

- By using this, we can also remove elemets from a collection.


#### Methods:

- public boolean hasNext()

- public Object next()

- public void remove()

#### Example of Iterations through Iterator Interface:

Iterator itr = collection.iterator(); while(itr.hasNext()){ System.out.println(itr.next()); }

The diagram traces `ArrayList → AbstractList → List → Collection → Iterable`. ArrayList uses a dynamic array, supports duplicates, retains insertion order and allows random access by index. It is unsynchronized. The notes compare it to a C++ vector. The size can change as elements are added or removed.

```java
public class ArrayList<E> extends AbstractList<E>
        implements List<E>, RandomAccess, Cloneable, Serializable
```

Adding, iterating and inserting at a position:

```java
ArrayList<String> list1 = new ArrayList<>();
list1.add("Ram");
list1.add("Raghav");
list1.add("Raghunandan");
System.out.println(list1);

Iterator<String> itr = list1.iterator();
while (itr.hasNext()) {
    String s = itr.next();
    System.out.println(s);
}
list1.add(1, "Raghupati");
System.out.println(list1); // [Ram, Raghupati, Raghav, Raghunandan]

ArrayList<String> list2 = new ArrayList<>();
list2.add("Hey Ram");
list2.add("RajaRam");
list1.addAll(list2);
System.out.println(list1);

ArrayList<String> list3 = new ArrayList<>();
list3.add("Siya Ram");
list3.add("Jai Ram");
list1.addAll(0, list3);
System.out.println(list1);
```

*Source: Handwritten pages 3–5, Typed page 4, Typed page 5 through page 6, Handwritten pages 6–7.*

### Traverse in both directions with ListIterator

#### LISTITERATOR (1.2V):

- It is a Predefined Interface available in the “java.util.” package. It works as a Cursor specially made for List.

- By using this, we can retrieve the values in both forward and backward direction.

- By using this, we can also remove elemets from a collection. Methods

- public boolean hasNext()

- public Object next()

- public boolean hasPrevious()

- public Object previous()

- public void remove()

#### Example of Iterations in forward direction through ListIterator Interface:

ListIterator litr = collection.listIterator(); while(litr.hasNext()){ System.out.println(itr.next()); }

#### Example of Iterations in backward direction using ListIterator Interface:

while(litr.hasPrevious()){ System.out.println(litr.previous()); }

`java.util.ListIterator<E>` extends `Iterator<E>`. The example uses its forward traversal methods.

```java
List<String> city = Arrays.asList("Boston", "San Diego", "Las");
ListIterator<String> listIterator = city.listIterator();
while (listIterator.hasNext()) {
    System.out.println(listIterator.next());
}
```

The handwritten output lists Boston, San Diego, Las Vegas, Houston, Miami and Austin. The initializer shows only three strings.

*Source: Typed page 7, Handwritten pages 8–9.*

### How a LinkedList stores the same sequence

#### LINKEDLIST(1.2V):

- It is a Predefined class present in “util” package. And the fully qualified name of this implementation class of List interface is “java.util.LinkedList”.

- It follows insertion order of elements

- Linkedlist internally uses a doubly linkedlist to store the data.

- LinkedList will store data interms of nodes. Each node holds the data and the address of the next node.

- LinkedList will allow both duplicate values and Null values.

- LinkedList is a non-synchronized class.

**Figure.** Nodes are shown as data/address pairs: (10, 10001) → (12, 10002) → (15, 10003) → (21, null).


#### Profile of LinkedList:

#### Constructors:

- LinkedList()

- LinkedList(Collection)

LinkedList uses a doubly linked list. It preserves insertion order, accepts duplicates and is unsynchronized. Inserting or removing a node can avoid shifting the remaining elements.

```java
LinkedList<String> al = new LinkedList<>();
al.add("Ravi");
al.add("Vijay");
al.add("Ravi");
al.add("Ajay");
Iterator<String> itr = al.iterator();
while (itr.hasNext()) {
    System.out.println(itr.next());
}
```

Output, one name per line: Ravi, Vijay, Ravi, Ajay.

*Source: Typed page 11 through page 12, Handwritten pages 8–9.*

### Compare ArrayList and LinkedList

#### Differences Between ArrayList and LinkedList

ArrayList LinkedList ArrayList Internally Follows a Dynamic LinkedList Internally follows a Array datastructure called as Doubly Linked List Insertion and deletion operations at the It provides efficient insertion and end of the list are effective, but insertion removal of elements at both end of the list or removal of elements in the middle of and middle of the list. the list requires subsequent shifting of elements. Time complexity of insertion or Time complexity of insertion or retriving retrieving elements in the middle of the elements at beginnning or end of the list list takes O(n) time complexity due to are faster taking O(1). shifting. It requires less memory space It requires more memory space because a node stores references of both previous and next node addresses. To retrieve elements, it takes O(1) time To retrieve elements it takes O(n) time complexity complexity.

| ArrayList | LinkedList |
|---|---|
| Uses a resizable array. | Uses a doubly linked list. |
| Removal within the array can shift later entries. | Relinking nodes avoids shifting entries. |
| Implements List. | Implements List and Deque. |
| Array slots are contiguous. | Node locations need not be contiguous. |
| Notes give a default capacity of 10. | Starts with an empty list of nodes. |

*Source: Typed page 13 through page 14, Handwritten pages 12–15.*

### Practice with lists

#### ArrayList Questions

1. Create a Java Application where we need to create an ArrayList Object and perform the following operations

1. Add five elements to the ArrayList Object

2. Print the ArrayList

3. Remove the element from the second index

4. Add a new element in the second index

5. Replace the third index with a new element.

6. Print the ArrayList by using Iterator.

2. Create a Java Application where we need to create an ArrayList Object by using Integer as its Generic type. Add a few elements to it and print the list in forward and backward directions by using ListIterator.

3. Create a Java Application where we need to create an ArrayList Object by using Integer as its Generic type, add 100 elements to it, and print all the elements alternatively by using Iterator.

4. Create a Java Application where we need to create two ArrayList Objects by using Integer as its Generic type, add multiples of 2 to the first ArrayList and multiples of 3 to the second ArrayList. Display the values of ArrayList2 which are present in ArrayList1.

5. Create a Java Application where we need to create an ArrayList Object by using Integer as its Generic type, add a few elements to it, and print all the elements using the ForEach loop.

6. Create a Java Application where we need to create an ArrayList Object by using Integer as its Generic type, Add a few elements to it, then print all the values in ascending order.

7. Create a Java Application where we have one class Student, it contains private fields like student ID, student Name, and student Marks without initialization. Initialize these private fields by using both setter Injection and Constructor injection. Add the data of 5 students and then create an ArrayList object by using the Student class as its Generic type. Add the data of all students to this ArrayList and then display all of them. Note: Create the ArrayList Object in a separate user defined class.

#### LinkedList Questions

1. Create a Java Application where we need to create a LinkedList Object by using Integer as its Generic type, add 5 elements to the LinkedList, remove the element at the second index of the list, add a new element at the second index of the list, replace the third index element with a new element and print the LinkedList by using ListIterator in both forward and backward directions.

2. Create a Java Application where we need to create a LinkedList Object by using Integer as its Generic type, add a few elements to it, remove the middle element, and print the LinkedList.

3. Create a Java Application where we need to create a LinkedList Object by using Integer as its Generic type, add a few elements to it, remove the first and last element of the LinkedList, and print the LinkedList.

4. Create a Java Application where we need to create a LinkedList Object by using Integer as its Generic type, add a few elements to it, and sort the elements without using the sort method.

*Source: Typed page 9, Typed page 14.*

### List method reference

#### Constructors:

- ArrayList()

- ArrayList(int)

- ArrayList(Collection)

#### Methods:

- public int size()

- public boolean isEmpty()

- public boolean add(Object)

- public void add(int, Object)

- public boolean add(Collection)

- public boolean addAll(int, Collection)

- public boolean remove(Object)

- public E remove(int index)

- public boolean removeAll(Collection)

- public Object set(int, Object)

- public Object get(int)

- public boolean contains(Object)

- public boolean containsAll(Object)

- public boolean equals(Object)

- public void clear()

- public Object clone()

- public int lastIndexOf()

- public int indexOf()

- public Iterator iterator()

- public ListIterator listIterator()


- public List subList(int from-index, int to-index)

- public Object[] toArray()

- public int hashcode()

- public boolean retainAll(Collection)

| Method | Purpose |
|---|---|
| `add(int index, E element)` | Inserts at a position. |
| `ensureCapacity(int requiredCapacity)` | Increases available capacity if needed. |
| `get(int index)` | Reads an element by position. |
| `lastIndexOf(Object o)` | Finds the last occurrence, or −1 if absent. |
| `clone()` | Returns a shallow copy. |
| `indexOf(Object o)` | Finds the first occurrence, or −1 if absent. |
| `remove(int index)` | Removes an element by position. |
| `protected removeRange(int fromIndex, int toIndex)` | Removes elements from a range. |
| `replaceAll(UnaryOperator<E> operator)` | Applies a replacement operation to each element. |
| `retainAll(Collection<?> c)` | Keeps elements also present in c. |
| `set(int index, E element)` | Replaces an element by position. |
| `sort(Comparator<? super E> c)` | Sorts using the comparator. |
| `subList(int fromIndex, int toIndex)` | Returns a view of a range. |
| `trimToSize()` | Trims capacity to the current size. |

The remaining methods listed are `add(E e)`, `clear()`, `toArray()`, `iterator()`, `isEmpty()`, `contains(Object o)`, `listIterator()`, `addAll(Collection<? extends E> c)`, `remove(Object o)`, `removeIf(Predicate<? super E> filter)` and `<T> T[] toArray(T[] a)`.

#### Methods:

- public int size()

- public boolean isEmpty()

- public boolean add(Object)

- public void add(int, Object)

- public boolean add(Collection)

- public boolean addAll(int, Collection)

- public void push(Object)

- public boolean offer(Object)

- public boolean offerFirst(Object)

- public boolean offerLast(Object)

- public void addFirst(Object)

- public void addLast(Object)

- public boolean remove(Object)

- public E remove(int index)

- public boolean removeAll(Collection)

- public Object pop()

- public Object pollFirst()

- public Object pollLast()

- public Object poll()

- public Object removeFirst()

- public Object removeLast()

- public Object removeFirstOccurance(Object)

- public Object removeLastOccurance(Object)

- public Object set(int, Object)

- public Object get(int)

- public Iterator iterator()

- public ListIterator listIterator()

- forEach(Lambda Expression)

- public Object peek()


- public Object peekFirst()

- public Object peekLast()

- public Object getFirst()

- public Object getLast()

- public Object clone()

- public int lastIndexOf()

- public int indexOf()

- public boolean contains(Object)

- public boolean containsAll(Object)

- public boolean equals(Object)

- public void clear()

- public List subList(int from-index, int to-index)

- public Object[] toArray()

- public int hashcode()

- public boolean retainAll(Collection)

*Source: Typed page 8 through page 9, Handwritten pages 38–40, Typed page 12 through page 13.*

**Checkpoint.** Start with Ravi, Vijay, Ravi. Insert Ajay at index 1, then remove the element at index 0. Predict the sequence before trying it in Java.

## 3. Stacks, queues and deques — choosing who goes next

Imagine three jobs arrive in order: A, B, C. A first-in, first-out queue takes A next. A last-in, first-out stack takes C. A deque gives you access to both ends.

### Process arrivals with a queue

A queue holds elements awaiting processing. FIFO is one ordering policy. A priority queue processes elements according to priority and disallows null elements.

```java
Queue<String> q1 = new PriorityQueue<>();
Queue<String> q2 = new ArrayDeque<>();
```

#### Queue(1.5V):

- It is a predefined interface present in util package, and the fully qualified name of this interface is “java.util.Queue”

- It is a sub-interface of Collection which was introduces in java version 1.5

- Internally Queue follows dynamic array and the elements in queue are arranged according to FIFO principle(First In First Out) i.e., the elements will be added from the tail and retrieved from the head.


- Queue is by default a non synchronised i.e., it doesn’t provide Thread safety.

- Queue allows duplicate values but it doesn’t allow null values. Queue doesn’t support random accessing of elements.

- But null values and random accessing of elements is possible when the implementation is provided by LinkedList.

- Its implementation classes are PriorityQueue, ArrayDeque and LinkedList.

#### Heirarchy:

#### Methods:

- Public boolean add(Object)

- public boolean offer(Object)

- public Object peek()

- public Object element()

- public Object remove()

- public Object poll()

- and all methods from Collection Interface are available to use here.

*Source: Handwritten pages 8–9, Typed page 16 through page 17.*

### Work at either end with a deque

Deque extends Queue. A double-ended queue supports insertion and removal at either end. ArrayDeque implements Deque using a resizable array. The notes describe it as having no fixed capacity restriction and compare its speed with ArrayList and Stack.

```java
Deque<String> deque = new ArrayDeque<>();
deque.add("Gautam");
deque.add("Karan");
deque.add("Ajay");
for (String str : deque) {
    System.out.println(str);
}
```

Output: Gautam, Karan, Ajay, on separate lines.

#### Deque(1.6V):

- It is a Predefined Interface present in util package and the fully qualified name of this interface is “java.util.Deque” which was introduced in 1.6 version of Java


- it is a sub-interface of Queue. By using this interface, we can perform adding and retrieval of elements from both head and tail of the Object.

- By using this interface, we can satisfy both LIFO and FIFO principles.

- Its implementation classes are ArrayDeque and LinkedList.

#### Methods:

- public boolean add(Object)

- public boolean offer(Object)

- public void addFirst(Object)

- public void addLast(Object)

- public boolean offerFirst(Object)

- public boolean offerLast(Object)

- public Object element()

- public Object peek()

- public Object peekFirst()

- public Object peekLast()

- public Object getFirst()

- public Object getLast()

- public Object remove()

- public Object poll()

- public Object pollFirst()

- public Object pollLast()

- public Object removeFirst()

- public Object removeLast()

- public boolean isEmpty()

- All other methods that are present in Collection and Queue Interface are present in this interface.

#### ArrayDeque(1.6V):

- It is a predefined class present in util package and the fully qualified name of this class is “java.util.ArrayDeque”.

- It is a Non-Synchronized class, meaning – it does not provide Thread safety.

- Internally ArrayDeque follows a dynamic Array whose initial capacity is 17 and upon reaching its maximum capacity, it increases its capacity as (currentCapacity*2)+2

- It allows duplicate values, but no null values are accepted.


- It follows Insertion Order but random accessing is not possible.

#### Constructors:

- ArrayDeque()

- ArrayDeque(int)

- ArrayDeque(Collection)

#### Methods:

All methods from Deque, Queue and Collection Interface are available in this class to use.

#### ArrayDeque Questions:

1. Create a Java Application where we need to create an ArrayDeque Object with Integer as its generic type, add few elements from head and tail to it, retrieve the elements from head and tail, Print the ArrayDeque and then remove the elements from head and tail and then iterate the Object to print the elements in it after all Operations.

*Source: Handwritten pages 11–12, Typed page 18 through page 20.*

### Trace a stack with push, peek and pop

Stack extends Vector and models last-in, first-out access. It inherits Vector operations and adds operations such as push, pop and peek.

```java
Stack<Integer> st = new Stack<>();
System.out.println(st.empty()); // true
st.push(12);
st.push(21);
st.push(18);
System.out.println(st);         // [12, 21, 18]
System.out.println(st.empty()); // false
System.out.println(st.peek());  // 18
st.pop();
System.out.println(st);         // [12, 21]
System.out.println(st.peek());  // 21
```

Stack(1.0V)

- Stack is a predefined class present in util package and the fully qualified name of this class is “java.util.Stack”

- It was introduced in java version 1.0 and hence it is also known as Legacy class.

- It is an Implementation class of List interface and a subclass of Vector

- Internally it follows dynamic array and follows LIFO principle.(Last In First Out)


- All the methods that are available in List interface and Vector class is available in this class but are not recommended to use.

- Stack allows duplicate values and null values.

- Stack follows Insertion order. it allows random access. But is not recommended to use.

- Stack’s default capacity is 10 and upon reaching its maximum limit, stack doubles its capacity.

- As Vector is a Synchronized class, Stack, a Subclass of Vector is also a synchronized class. and due to this, performance is compromised.

#### Constructors:

Stack()

#### Methods:

- public void push(Object)

- public Object peek()

- public Object pop()

- public int search(Object)

- public boolean empty()

#### Stack Questions

1. Create a Java Application where we need to create a Stack Object by using String as its generic type, add few elements to it, and print all the elements using Stack specific Operations.

2. Input Output: {[()]} Valid {}[]() Valid {[]()} Valid }[]{ invalid {[(])} invalid

*Source: Handwritten pages 12–15, Typed page 15 through page 16.*

### Process by priority

#### PriorityQueue(1.5V):

- It is a predefined class present in util package and the fully qualified name of this class is “java.util.PriorityQueue”.

- It is the implementation class of Queue interface which was introduced in java version 1.5

- Internally this class uses a dynamic array to store and retrieve the elements and also follows Binary Tree algorithm to internally arrange elements.

**Figure.** Collection (1.2) → Queue (1.5) → Deque (1.6) and PriorityQueue (1.5). Deque → LinkedList (1.2) and ArrayDeque (1.6).


- In PriorityQueue, the head of the Object is always prioritized to store the smallest value avaiable in the entire object.

- The remaining elements are arranged in random order.

- It is a Non-Synchronised class which doesn’t provide thread safety.

- It allows duplicate values but doesn’t allow null values to be stored in it.

- This class doesn’t follow insertion order.

- The default capacity of PriorityQueue is 11 and upon reaching the capacity, it automatically increases its size as (initial capacity *2)+2

#### Constructors:

- PriorityQueue()

- PriorityQueue(int)

- PriorityQueue(Collection)

- PriorityQueue(Comparator)

- PriorityQueue(int, Comparator)

#### Methods:

- All the methods from Collection and Queue are available in this class to use.

#### PriorityQueue Questions:

1. Create a Java Application where we need to create a PriorityQueue Object with integer as its generic, add few elements to it and print the PriorityQueue.

2. Create a Java Application where we need to create a PriorityQueue Object with integer as its generic, add few elements to it and retrieve the values in ascending order.

3. Create a Java Application where we need to create a PriorityQueue Object with integer as its generic, add few elements to it and retrieve the values in descending order.

4. Create a Java Application where we need to create a PriorityQueue Object with userdefined class as its generic, add n objects to the Object and print the values in ascending order of integers.

| Action | Methods written in the margin |
|---|---|
| Add an element | `add()`, `offer()` |
| Remove the head | `remove()`, `poll()` |
| Read the head | `element()`, `peek()` |

```java
PriorityQueue<String> queue = new PriorityQueue<>();
queue.add("Amit Sharma");
queue.add("Vijay Raj");
queue.add("Jaishankar");
queue.add("Raj");
System.out.println("head: " + queue.element());
System.out.println("head: " + queue.peek());
Iterator<String> itr = queue.iterator();
while (itr.hasNext()) {
    System.out.println(itr.next());
}
queue.remove();
queue.poll();
Iterator<String> itr2 = queue.iterator();
while (itr2.hasNext()) {
    System.out.println(itr2.next());
}
```

Both head reads give Amit Sharma. The handwritten traversal shows Amit Sharma, Raj, Jaishankar, Vijay Raj. After the two removals it shows Raj, Vijay Raj. The iterator order shown is an example.

*Source: Typed page 17 through page 18, Handwritten page 10.*

**Checkpoint.** For jobs A, B and C, write the removal order for a FIFO queue and for a stack. What extra information would you need for a priority queue?

## 4. Sorting — deciding what comes first

You have a list of students and their marks. Sorting names alphabetically and ranking marks from highest to lowest use different rules. Java lets you express the rule separately from the sorting algorithm.

### Natural ordering with Comparable

#### COMPARABLE

- Comparable is a predefined Interface present in lang package. Its fully qualified name is “java.lang.Comaparable” which consists of an abstract method like public abstract int compareTo(Object);

- It is not necessary to import Comparable Interface because that Interface is present in lang package and lang package is a default import to the compiler. And all wrapper classes inherit this comparable Interface and overrides compareTo(Object) method.

- Due to this, whenever we create an list object by keeping wrapper class as generic and when we use Collections.sort(List) method then automatically this method will sort the elements with the help of overridden compareTo(Object) method in that respective wrapper class.

- when we are dealing with user defined generics and if we want to sort the elements based on our requirements then we must inherit comparable interface by keeping generic as our respective user defined class and as it is an interface we should override the compareTo(Object) method and provide its functionality to get our elements sorted in the Collection Object.

- But by using Comparable Interface we can sort elements based on single column or single type of values like Age / Name. This is a drawback of using Comparable Interface, So as to overcome this drawback we need to use Comparator Interface for Sorting the elements based on multiple elements /columns.

`java.lang.Comparable` defines a natural ordering for user-defined objects. The notes give ID, age, name and salary as possible properties. `Collections.sort(list)` uses the ordering defined by `compareTo`. The employee example returns 0 for equal IDs, 1 for a greater ID and −1 for a smaller ID.

```java
class Emp implements Comparable<Emp> {
    int id;
    String name;
    int salary;

    Emp(int id, String name, int salary) {
        this.id = id;
        this.name = name;
        this.salary = salary;
    }

    public int compareTo(Emp e) {
        if (id == e.id) return 0;
        if (id > e.id) return 1;
        return -1;
    }
}

ArrayList<Emp> al = new ArrayList<>();
al.add(new Emp(101, "Sulabh", 4000));
al.add(new Emp(100, "Rakesh", 3000));
al.add(new Emp(102, "Aditya", 3500));
Collections.sort(al);
```

Page 18 also sketches printing entries with an iterator before and after sorting. Its iterator refers to variables from the previous set example.

*Source: Typed page 10, Handwritten pages 16–18.*

### Choose another order with Comparator

#### COMPARATOR

- It is a predefined Interface present in “ java.util “ package it consists of an abstract method like public abstract int compare(Object, Object)

- It is necessary to import Comparator Interface from “ java.util ” package.

- When we implement Comparator interface we must override compare method and should provide functionality to that method.

- When we deal with user defined classes then we need to mention generic of Comparator as User defined class name.

- After creating object of classes which are implementing Comparator interface, we need to give list object and Comparator object both as parameters to “Collections.sort ( Object, Object )”. By using Comparator we can create multiple classes which are Implementing Comparator interface and can sort elements based on compare (Object, Object) method functionality.


| Comparable | Comparator |
| --- | --- |
| Comparable | Comparator |
| Comparable provides a single Sorting sequence. In other words, we can sort the collection based on a single element such as id, name, price. | The comparator provides Multiple Sorting Sequences. In other words, we can sort the collection based on multiple elements such as id, name, price etc. |
| Comparable affects the original class, i.e. the actual class is modified. | Comparator doesn’t affect the original class i.e. the actual class is not modified. |
| Comparable provides “compareTo()” method to sort the elements. | Comparator provides “compare()” method to sort the elements. |
| Comparable is present in “java.lang” package. | Comparator is present in “java.util” package. |
| We can sort the list elements of Comparable type by Collections.sort(List) method. | We can sort the list elements of comparator type by Collections.sort(List, Comparator) method. |

| Comparable | Comparator |
|---|---|
| Supplies the class's natural ordering. | Supplies separate sorting orders. |
| Implemented by the original class. | Can be defined outside the original class. |
| `compareTo()` | `compare()` |
| `java.lang` | `java.util` |
| `Collections.sort(list)` | `Collections.sort(list, comparator)` |

```java
class Student implements Comparable<Student> {
    Integer marks;

    Student(Integer marks) { this.marks = marks; }

    public String toString() { return "" + this.marks; }

    public int compareTo(Student stu) {
        return this.marks.compareTo(stu.marks);
    }
}

TreeSet<Student> set = new TreeSet<>();
set.add(new Student(500));
set.add(new Student(300));
set.add(new Student(400));
set.add(new Student(100));
set.add(new Student(200));
System.out.println("Sort elements in ascending order: " + set);
// [100, 200, 300, 400, 500]
```

*Source: Typed page 10 through page 11, Handwritten pages 22–23, Handwritten page 27.*

**Checkpoint.** Two students earn the same mark. How would you use their names to break the tie?

## 5. Sets — keeping distinct values

A student attends class twice. The attendance log has two entries, but the set of students who attended contains their name once. Start by asking whether a name is present, then decide whether the order of the names matters.

### Recognize a set

#### Set(1.2V):

- It is a Predefined Interface present in util package and the fully qualified name of this interface is “java.util.Set”.

- It is a Sub-Interface of Collection interface which was introduced in java version 1.2.

- This interface is used to store only unique type of Objecs i.e., No duplicates are allowed.

- It allows null values but only One.

- Set doesn’t follow insertion order.

- Its implementation classes are HashSet, LinkedHashSet, TreeSet.

- Set doesn’t provide any new methods i.e., we have to use whatever methods which are present in Collection interface.

#### Heirarchy:

**Figure.** Set (1.2) → SortedSet (1.2) → NavigableSet (1.6) → TreeSet (1.2). Set → HashSet (1.2) → LinkedHashSet (1.4).

*Source: Typed page 20 through page 21.*

### Try HashSet and LinkedHashSet

HashSet extends AbstractSet and implements Set, Cloneable and Serializable. It uses hashing, rejects duplicates, allows a null element, is unsynchronized and provides no insertion-order guarantee. The margin lists union, intersection and difference.

LinkedHashSet extends HashSet. It also rejects duplicates, allows a null element and is unsynchronized.

```java
HashSet<String> hs = new HashSet<>();
hs.add("LKO");
hs.add("KNP");
hs.add("GKP");
Iterator<String> itr = hs.iterator();
while (itr.hasNext()) {
    System.out.println(itr.next());
}

LinkedHashSet<String> lhs = new LinkedHashSet<>();
lhs.add("LKO");
lhs.add("KNP");
lhs.add("GKP");
Iterator<String> litr = lhs.iterator();
while (litr.hasNext()) {
    System.out.println(litr.next());
}
```

#### HashSet(1.2V):

- It is a Predefined class present in util package and the fully qualified name of this class is “java.util.HashSet”.

- It is the direct implementation class of Set interface which was introduced in java version 1.2

- It doesn’t allow duplicate values.

- It allows null values but only one.

- It allows heterogeneous type of data.

- It doesnot follow insertion order because it follows hashing mechanism.

- Internally it follows Hashtable datastructure and based on hashing mechanism the objects will be stored in random order.

- It is a non synchronised class, meaning – it doesn’t provide thread safety

- The default capacity of HashSet is 16

- Whenever the number of elements reach its 75% of the capacity, this Object automatically doubles its capacity.

#### Constructors:

- HashSet()

- HashSet(int)

- HashSet(int, float)

- HashSet(Collection)

#### Methods:

- All methods which are present in Collection interface are available in HashSet.

#### HashSet Questions

1. Create a Java Application where we need to create a Hashset Object (Rawtype), add a few elements to it, and print the HashSet.

2. Create a Java Application where need to create a HashSet Object with Integer as its Generic Type, add 1 - 10 Numbers to it and print the HashSet.

3. Create a java application where we need to create object of hashset class and add duplicate values and null values then display the elements using iterator.

4. Create a Java Application where we need to create two HashSet Objects, add a few elements to both the Objects and print the common elements from it.

#### LinkedHashSet(1.4V):

- It is a predefined class present in util package and its fully qualified name is “java.util.LinkedHashSet”.


- It is a Subclass of HashSet which was introduced in 1.4 version of Java.

- It follows Insertion Order because along with Hashtable, LinkedHashSet also follows doubly Linked List datastructure.

- It is a Non-Synchronised class, meaning – it does not provide thread safety operations.

- It doesn’t allow duplicate values but allows only one null value.

- Its default capacity is 16 and the load factor is 75%.

#### Constructors:

- LinkedHashSet()

- LinkedHashSet(int)

- LinkedHashSet(int, float)

- LinkedHashSet(Collection)

#### Methods:

All methods that are present in Collection interface are available in this class.

#### LinkedHashSet Questions

1. Create a java application where we need to create object for LinkedHashSet class and add only Integer type of values, Create second object for LinkedHashset add only Integer values including the values of previous object of LinkedHashSet then display all these values including the sum of all these values by using iterator.

2. Create a java application where we have an array of integer remove duplicate elements and preserve the order of the remaining elements using a LinkedHashSet.

*Source: Handwritten pages 15–16, Typed page 21 through page 22.*

### Combine and compare sets

The notes compare ordering by ID, name or price. They use these two sets:

- Set 1: `[22, 45, 33, 66, 55, 34, 77]`
- Set 2: `[33, 2, 83, 45, 3, 12, 55]`

| Operation | Method on set 1 | Result as written |
|---|---|---|
| Intersection — elements present in both | `retainAll(set2)` | `[33, 45, 55]` |
| Union — elements from either set | `addAll(set2)` | `[2, 3, 12, 22, 33, 34, 45, 55, 66, 77, 83]` |
| Difference — elements present only in set 1 | `removeAll(set2)` | `[66, 34, 22, 77]` |

*Source: Handwritten pages 22–23.*

### Keep elements sorted with TreeSet

TreeSet extends AbstractSet and implements NavigableSet. It keeps unique elements in sorted order and is unsynchronized. The notes describe its self-balancing binary search tree (red-black tree), fast retrieval and natural ascending order. With natural ordering, elements must be mutually comparable and null is disallowed.

```java
TreeSet<Integer> ts = new TreeSet<>();
ts.add(18);
ts.add(12);
ts.add(21);
ts.add(60);
ts.add(55);
System.out.println(ts);
System.out.println(ts.pollFirst());
System.out.println(ts.pollLast());
System.out.println(ts.descendingSet());

TreeSet<String> set = new TreeSet<>();
set.add("A");
set.add("B");
set.add("C");
set.add("D");
set.add("E");
System.out.println(set.headSet("C", true));            // [A, B, C]
System.out.println(set.subSet("A", false, "E", true)); // [B, C, D, E]
System.out.println(set.tailSet("C", false));           // [D, E]
```

SortedSet orders elements naturally or with a comparator. Its iterator visits them in ascending order. Page 20 lists `comparator()`, `first()`, `headSet(E toElement)`, `last()`, `spliterator()` and `tailSet(E fromElement)`. The last three handwritten descriptions refer to map operations and do not match the named SortedSet methods. The first three describe obtaining the ordering comparator (null for natural ordering), the first element and the portion strictly below the upper bound.

```java
SortedSet<String> cars = new TreeSet<>();
cars.add("Audi");
cars.add("BMW");
cars.add("Mercedes");
cars.add("Baleno");
for (String car : cars) {
    System.out.println(car);
}
System.out.println(cars.first());
System.out.println(cars.last());
System.out.println(cars.headSet("Baleno"));
System.out.println(cars.tailSet("Audi"));
```

#### SortedSet(I):

- It is a predefined Interface present in “java.util” Package.

- It is a Sub interface of Set interface which was introduced in the version 1.2.

- It follows “Sorted Order” i.e., the elements will be stored in ascending order by default.

- It doesn’t allow duplicate values. it allows null values but only once when the object is empty.

- It doesn’t allow heterogeneous type of data, if we try to store heterogeneous type of data, it throws ClassCastException

- Its implementation class is “TreeSet”.


#### Methods:

- public Object first()

- public Object last()

- public SortedSet headSet(Object)

- public SortedSet tailSet(Object)

- public SortedSet subSet(Object, Object)

#### NavigableSet(I):

- It is a Predefined Interface present in Util Package.

- It is a Sub interface of SortedSet.

- It was introduced in the version 1.6 of Java

- It follows “Sorted Order” i.e., the elements will be stored in ascending order by default.

- It doesn’t allow duplicate values, it allows null values but only once when the object is empty.

- It doesn’t allow heterogeneous type of data, if we try to store heterogeneous type of data, it throws ClassCastException

- Its implementation class is “TreeSet”.

- The main purpose of NavigableSet is to navigate the elements from head to tail of the Object. That is we can retrieve the elements in both forward and backward directions, we can iterate the elements in descending order or we can retrieve the descending set.

#### Methods:

- All Methods from SortedSet, Set and are available here in this Interface.

- Some extra methods are:

  - public Object pollFirst()

  - public Object pollLast()

  - public Iterator descendingIterator()

  - public Set descendingSet()

  - public Object higher(Object)

  - public Object lower(Object)

#### TreeSet(C):

- It is a Predefined class present in Util Package

- It was introduced in the version 1.2

- It is an implementation class of NavigableSet, SortedSet, Set, Collection


- It doesn’t allow duplicate elements and by default, elements will be arranged in ascending order.

- Internally, it follows Binary Search Tree data structure. We also call it as self balancing tree.

- It is a non-synchronized class, meaning it doesn’t provide thread safety operations.

#### Constructors:

- TreeSet()

- TreeSet(Comparator)

- TreeSet(Collection)

- TreeSet(SortedSet)

#### Methods:

All the methods of NavigableSet, SortedSet, Set, Collection can be used here in TreeSet

#### TreeSet Questions

1. Create a Java Application where we need to create an object for TreeSet, add only integer type of values then display all these values in both ascending and descending order.

2. Create a Java Application Where we need to create a TreeSet Object and perform the following operations:

1. Add a few elements to it.

2. Retrieve the values which are less than a given value and greater than a given value.

3. Retrieve the values that are in between the range of two specific values

4. Retrieve the first and last elements

5. Remove the first and last elements

6. Convert the set to descending order and add two elements

7. Print the set in descending order by using a descending iterator

8. Print the value that is next greater than the given value

9. Print the value that is next lesser than the given value.

3. Create a Java Application where we need to create an object of TreeSet and add multiple employee salaries to the object then display the values of Highest and Lowest salaries, then display the range of salaries, Then salaries which are less than the given value and the salaries which are greater than the given value.

*Source: Handwritten pages 18–21, Typed page 22 through page 24.*

### Set method reference

| Method | Description |
|---|---|
| `boolean add(E element)` | Inserts a new element. Returns false if it was already present. |
| `boolean addAll(Collection data)` | Adds elements of the specified collection. |
| `void clear()` | Removes the elements while retaining the set object. |
| `boolean contains(Object element)` | Tests membership. |
| `int hashCode()` | Returns the set's integer hash code. |
| `Iterator<E> iterator()` | Provides access to the elements one by one. |

*Source: Handwritten pages 24–25.*

**Checkpoint.** Given Monday’s attendees and Tuesday’s attendees, how would you find the students who attended both days?

## 6. Maps — looking up a value by key

Suppose you know a student’s ID and want their name. In a map, the ID is the key and the name is its value. Start with one lookup, then explore what happens when you update the same key.

### Store and update entries with HashMap

HashMap extends AbstractMap and implements Map. A key uniquely identifies an entry. The associated value is the object stored for that key. Inserting another value under the same key replaces the previous value. HashMap permits one null key and multiple null values, is unsynchronized and provides no ordering guarantee. In `HashMap<K,V>`, K is the key type and V is the value type.

```java
HashMap<Integer, String> hm = new HashMap<>();
hm.put(1, "SRGI");
hm.put(2, "SRIMT");
hm.put(3, "SRIBM");
System.out.println(hm);
hm.put(3, "SRISA");
System.out.println(hm);

HashMap<Integer, String> map = new HashMap<>();
map.put(5, "B.Tech");
map.put(6, "M.Tech");
hm.putAll(map);
System.out.println(hm);
hm.remove(3);
System.out.println(hm);
```

The handwritten example also shows `hm.putIf(4, "SR")`, `hm.removeAll(map)` and `hm.removeIf(5)`. These are not HashMap methods.

#### 2-D Collection Framework:

#### Heirarchy:

#### Map:

- It is a Predefined interface introduced in java version 1.2 which is present in util package. The fully qualified name of this interface is “java.util.Map”.

- Whenever we want to store a group of individual objects in the form of key-value pairs, we will use Map.

- Both Keys and Values are objects and the combination of each and every key and value pair is called as an entry object.

- Hence, the group of entry objects can be considered as Map

- Without Map, we cannot create any entry object because Entry is an inner interface of Map.

- here, duplicate keys are not allowed but values can be duplicate and It doesn’t allow random access.

**Figure.** Map (1.2) → HashMap (1.2) → LinkedHashMap (1.4). Map → SortedMap (1.2) → NavigableMap (1.6) → TreeMap (1.2). Map and Dictionary (1.0) → Hashtable (1.0) → Properties (1.0).


- Its implementation classes are:

  - HashMap

  - LinkedHashMap

  - TreeMap

  - Hashtable

  - Properties

#### Methods:

- public Object put(Object key, Object value)

- public void putAll(Map)

- public void putIfAbsent(Object key, Object value)

- public Object get(Object key)

- public Object remove(Object key)

- public boolean remove(Object key, Object value)

- public Object replace(Object key, Object value)

- public int size()

- public void clear()

- public boolean isEmpty()

- public boolean equals(Object)

- public int hashcode()

- public Set entrySet()

- public Set keySet()

- public Collection values()

- public boolean containsKey(Object key)

- public boolean containsValue(Object value)

#### HashMap:

- It is a predefined implementation class of Map which was introduced in 1.2 version of java and is present in util package. Its fully qualified name is “java.util.HashMap”

- Internally, it follows hashtable datastructure to store data in the form of key- value pairs.

- The objects will be arranged in random order due to hashing mechanism

- It will allow heterogeneous type of data. But the keys should be unique and values can either be unique or duplicate.

- It is a non-synchronized class which doesn’t provide thread safety.

- The default capacity is 16 and the load factor is 0.75


#### Constructors:

- HashMap()

- HashMap(int)

- HashMap(int, float)

- HashMap(Map Object)

#### Methods:

The methods which are present in Map interface are available in this class.

*Source: Handwritten pages 25–26, Typed page 25 through page 26, Typed page 26 through page 27.*

### Visit keys, values and entries

A map associates unique keys with values. Each key–value pair is an entry. Use a key to search for, update or delete an entry. Values may repeat. The hierarchy shows SortedMap extending Map, TreeMap implementing SortedMap, HashMap implementing Map and LinkedHashMap extending HashMap. Use `keySet()` or `entrySet()` to traverse a view.

The handwritten page says TreeMap rejects null keys and values. Its natural ordering rejects null keys, but TreeMap permits null values.

| Method | Description |
|---|---|
| `V put(K key, V value)` | Inserts or replaces an entry. |
| `void putAll(Map map)` | Copies the mappings of the specified map. |
| `V remove(Object key)` | Deletes the entry for the key. |
| `V putIfAbsent(K key, V value)` | Associates the value if the key is absent or maps to null. |
| `Set<K> keySet()` | Returns the set view of the keys. |
| `void clear()` | Removes all entries. |
| `boolean containsValue(Object value)` | Tests whether an equal value exists. |
| `boolean equals(Object o)` | Compares the map with the specified object. |
| `V get(Object key)` | Returns the value associated with the key. |

```java
TreeMap<Integer, String> tm = new TreeMap<>();
tm.put(1001, "LKO");
tm.put(1000, "KNP");
tm.put(1002, "GKP");
for (Map.Entry<Integer, String> m : tm.entrySet()) {
    System.out.println(m.getKey() + " " + m.getValue());
}
```

A map entry is a key–value pair. An iterator over `entrySet()` provides access to the entries. For an entry obtained this way, changing the backing map after the iterator returns the entry can leave its behavior undefined, except for a supported change through the entry's own `setValue`.

| Method | Purpose |
|---|---|
| `getKey()` | Returns the key. |
| `getValue()` | Returns the associated value. The notes caution against using it after the entry has been removed. |
| `setValue(value)` | Replaces the value if supported. |
| `equals(o)` | Checks whether the other entry represents the same mapping. |
| `hashCode()` | Combines the key and value hash codes so equal entries have equal hashes. |
| `comparingByKey()` | Returns a comparator that orders entries by key. |
| `comparingByValue()` | Returns a comparator that orders entries by value. The handwritten description repeats “by key”. |

```java
(e.getKey() == null ? 0 : e.getKey().hashCode())
    ^ (e.getValue() == null ? 0 : e.getValue().hashCode())
```

*Source: Handwritten pages 28–30, Handwritten pages 34–35.*

### Choose an order for the keys

#### LinkedHashMap:

- it is a predefined implementation class of Map which was introduced in java version 1.4 and is present in util package, its fully qualified name is “java.util.LinkedHashMap”.

- internally, it follows hashtable and doubly linkedlist datastructure to store the data in the form of key-value pairs.

- The objects will be arranged in insertion order due to hashing mechanism. It will allow heterogeneous data where duplicate keys are not allowed and duplicate values are allowed.

- It is a non synchronised class which doesn’t provide any thread safety.

- its default capacity is 16 and the load factor is 0.75

#### Constructors:

- LinkedHashMap()

- LinkedHashMap(int)

- LinkedHashMap(int, float)

- LinkedHashMap(Map object)

#### Methods:

- All the methods from Map interface are available in this class.

SortedMap

- It is a sub interface of Map interface which is present in util package, its fully qualified name is “java.util.SortedMap”.

- It was introduced in java version 1.2

- It will store the Objects in the form of key value pairs where duplicate keys are not allowed and duplicate values are allowed.

- The main purpose of SortedMap is to store key value pairs(Entry Objects) in sorted order ans by default ascending order.


#### Methods:

- public Object firstKey()

- public Object lastKey()

- public SortedMap headMap(Object key)

- public SortedMap tailMap(Object key)

- public SortedMap subMap(Object key, Object value)

NavigableMap

- It is a sub interface of Map interface which is present in util package, its fully qualified name is “java.util.NavigableMap”.

- It was introduced in java version 1.6

- It will store the Objects in the form of key value pairs where duplicate keys are not allowed and duplicate values are allowed.

- It doesn’t allowed null keys but null values are allowed.

- The main purpose of NavigableMap is it will provide flexibility like where we can retrieve the map object in descending order and we can remove the entry object from both ends and we can retrieve next higher value or next lower value.

- its implementation class is TreeMap

#### Methods:

- public Object pollFirstEntry()

- public Object pollLastEntry()

- public Object firstEntry()

- public Object lastEntry()

- public Object higherKey(Object key)

- public Object lowerKey(Object key)

- public Object higherEntry(Object key)

- public Object lowerEntry(Object key)

- public NavigableSet descendingKeySet()

- public NavigableMap descendingMap()

#### TreeMap:

- it is a Predefined implementation class of NavigableMap, SortedMap and Map which is present in java.util.TreeMap and is introduced in 1.2 version of java.


- It stored Objects in the form of key value pairs where duplicate keys and null keys are not allowed and duplicate values and null values are allowed.

- Internally it follows Binary Search Tree data structure which is also called as self balancing tree.

- It is a non synchronised class which doesn’t provide thread safety.

- It will follow sorted order and doesn’t allow heterogeneous type of data.

#### Constructors :

- TreeMap()

- TreeMap(Comparator)

- TreeMap(Map Object)

- TreeMap(SortedMap)

#### Methods:

All the methods from Map, SortedMap and NavigableMap interface are available in TreeMap.

*Source: Typed page 27 through page 29.*

### Practice with maps

#### Map Questions

1. Create a Java Application where we need to create an object of HashMap class add the values in the form of key-value pairs then display all keys and values.

2. Create a Java Application where we need to create a HashMap Object. Add a few elements and then check whether a given Key element is present in the map and then print the key-value pairs by using the entrySet method. And then print only keys.

3. Create a Java Application where we need to create an object of LinkedHashMap class add the values in the form of key-value pairs then create a second object of Linked HashMap add the values including the previous object of Linked HashMap then display only keys.

4. Create a Java Application where we need to create an object of the TreeMap class add the values then display all the values in both ascending and descending order.

5. Create a Java Application where we need to create an object for the TreeMap insert some values to it and then print the values using the Entry interface and then, get the values of the map which are less than a given key and get the higher key than a specific value.

*Source: Typed page 29.*

**Checkpoint.** If you put two different names under the same ID, how many entries will that ID have? Predict which name a lookup returns.

## 7. Further reading — legacy classes and reference tables

You can now recognize the main collection families. Use this chapter when reading older Java code or when you need to look up an operation.

### Vector and Enumeration

Vector is a synchronized legacy class. It uses a dynamic array, supports generic and raw usage and has methods that predate the collection framework.

```java
Vector<String> vc = new Vector<>();
vc.add("HTML");
vc.add("DHTML");
vc.add("XHTML");
System.out.println(vc); // [HTML, DHTML, XHTML]
vc.remove("DHTML");
System.out.println(vc); // [HTML, XHTML]
```

Vector(1.0V)

- It is a Predefined class present in util package and the fully qualified name of this class is “java.util.Vector”.

- This class was introduced in java version 1.0 and is also known as Legacy class.

- Vector is a synchronized class, meaning - it provides Thread safety operations and hence, performance will be compromised.

- Vector allows Null values and Duplicate elements to be stored in it.

- Vector follows Insertion order and random accessing of elements is possible.

- The default capacity of a Vector is 10 and whenever the number of elements in a vector reach the capacity, the vector simply doubles its capacity.

#### Constructors:

Vector() Vector(int) Vector(Collection)

#### Methods:

- public void addElement(Object)

- public void insertElementAt(Object, int)

- public void setElementAt(Object, int)

- public void removeElement(Object)

- public void removeElementAt(int)


- public void removeAllElements()

- public Object elementAt(int)

- public Enumeration elements()

- public Object firstElement()

- public Object lastElement()

- public void setSize(int)

- public int capacity() And all methods from List Interface are available here in Vector to use.

#### Vector Questions

1. Create a Java Application where we need to create a Vector class Object by using Integer as its Generic type. Add few elements to it, replace the second element with a new element, add a new element at third index, then remove first and last element and then iterate through all the elements by using Legacy methods only.

Enumeration(1.0V)

- It is a Predefined Interface present in Util package, and the fully qualified name of this interface is “java.util.Enumeration”.

- This interface was introduced in Java version 1.0 and hence we call this interface as Legacy Cursor which is used to iterate only legacy classes.

- like Iterator, Enumeration also iterates the Objects only in Forward direction. But unlike Iterator, we cannot remove elements.

#### Methods:

- public boolean hasMoreElements()

- public Object nextElement()

| ArrayList | Vector |
|---|---|
| Unsynchronized. | Synchronized. Other threads may need to wait for the object's lock. |
| Notes describe typical growth of 50%. | Notes describe default growth of 100%. |
| Introduced in JDK 1.2. | Legacy class. |
| Traversed using an Iterator. | Traversed using Iterator or Enumeration. |

| | | |
|---|---|---|
| add | addAll | addElement |
| capacity | clear | clone |
| contains | containsAll | equals |
| firstElement | hashCode | indexOf |
| insertElementAt | isEmpty | iterator |
| lastElement | lastIndexOf | listIterator |
| remove | removeAll | removeElement |
| removeElementAt | removeIf | removeRange |
| retainAll | set | setElementAt |
| setSize | size | sort |
| spliterator | toArray | toString |
| trimToSize | | |

*Source: Handwritten pages 11–12, Typed page 14 through page 15, Handwritten pages 12–15, Handwritten page 40.*

### Dictionary, Hashtable and Properties

#### Dictionary(AC):

- It is a Predefined abstract class which is present in util package and the fully qualified name of this class is “java.util.Dictionary”.

- This class is introduced in 1.0 version of java.

- By using this class we can store the Objects in the form of key value pairs where keys cannot be duplicated or nullified and value can be duplicated or Nullified.

- By default all the methods which are present in this class are synchronized, hence dictionary is a synchronized class.

- Due to this, the Thread ssafety operations can be performed and hence, performance is compromised.

- Its implementation classes are “Hashtable” and “Properties”.

#### Constructors:

- Dictionary()

#### Methods:

- public Enumeration elements()

- public Object get(Object key)

- public boolean isEmpty()

- public Enumeration keys()

- public void put(Object key, Object value)

- public void remove(Object key)

- public int size()

#### Hashtable:

- it is a predefined implementation class of Map and Dictionary which is present in util package and its fully qualified name is “java.util.Hashtable”.

- it was introduced in java version 1.0 and hence also called as Legacy class.

- By using this class we can store the Objects in the form of key value pairs where keys cannot be duplicated or nullified and value can be duplicated or Nullified.

- It is a synchronized class and provides thread safety due to which performance is compromised.

- Internally it follows hashtable datastructure and all objects are arranged in a random order due to hashing mechanism.

- The default capacity of this class is 11 and the load factor is 0.75


#### Constructors:

- Hashtable()

- Hashtable(int)

- Hashtable(int, float)

- Hashtable(Map Object)

#### Methods:

All the methods from Map and Dictionary are available in this class for use.

Hashtable extends Dictionary and implements Map. It stores entries in buckets, using the hash code to help locate a key. Keys are unique. Hashtable is synchronized. The default initial capacity is 11 and the default load factor is 0.75. K denotes the key type and V the mapped value type.

| Method | Purpose |
|---|---|
| `clear()` | Clears the table. |
| `clone()` | Returns a shallow copy. |
| `compute(K key, BiFunction remappingFunction)` | Computes a mapping using the key and its current value, or null if absent. |
| `elements()` | Returns an enumeration of values. |
| `equals(Object o)` | Compares the specified object with the map. |
| `getOrDefault(key, defaultValue)` | Gets the mapped value or the supplied default. |
| `hashCode()` | Returns the map hash code. |
| `keys()` | Returns an enumeration of keys. |
| `keySet()` | Returns a set view of the keys. |
| `put(K key, V value)` | Associates a value with the key. |

#### Properties:

- It is a predefined class present in util package and the fully qualified name of this class is “java.util.Properties”.

- It was introduced in java version 1.0 and is also called as legacy class.

- It is by default synchronized which provided thread safety operations due to which performance is compromised.

- By using this class we can store the Objects in the form of key value pairs where keys cannot be duplicated or nullified and value can be duplicated or Nullified.

- In addition to this the main advantage of this class is to store data in an external file. This external file is created by using the extensions like .rbf or .properties

- Whenever we want to perform any frequent changes or updations, we can directly make those changes in the properties file instead of perdoeming changes in source code.

- Due to this, we can overcome repearted recompilation of our source code.

- It doesn’t allow heterogeneous data so whatever keys or values we want to add to the properties class should be a String type of value only.

#### Constructors:

- Properties()

#### Methods:

- public void setProperty(String key, String value)

- public void getProperty(String key)

- public void load(InputStream Object)

- public void store(OutputStream Object, String comments)

- public Enumeration propertyNames()

- and all other methods from Map and Dictionary are avaiable here to use.

Properties extends Hashtable. Property names and values are strings. A program can read or set properties in a file. Changing that file does not require recompiling the Java source. Properties can also represent system properties.

Create `test.properties`:

```properties
user=root
password=root
```

Read its contents:

```java
FileReader fr = new FileReader("test.properties");
Properties pp = new Properties();
pp.load(fr);
System.out.println(pp.getProperty("user"));
System.out.println(pp.getProperty("password"));
```

The handwritten code capitalizes the lookup keys as “User” and “Password”, which differ from the lowercase keys in the file.

| Method | Use in the notes |
|---|---|
| `load(Reader r)` | Loads properties from a reader. |
| `load(InputStream in)` | Loads properties from a stream. |
| `loadFromXML(InputStream in)` | Loads an XML properties document. |
| `getProperty(String key)` | Reads the string value for a key. |
| `setProperty(String key, String value)` | Sets a property using the underlying put operation. |
| `list(PrintStream out)` | Prints the property list. |
| `stringPropertyNames()` | Returns keys for string-valued properties with string keys. |
| `storeToXML(...)` | Writes properties in XML with a comment and encoding. The handwritten signature uses a Writer. |

*Source: Typed page 30 through page 31, Handwritten pages 32–33, Typed page 31, Handwritten pages 30–32.*

### Common Collection operations

#### Methods of Collection Interface

- public int size() Returns the number of elements in this collection.

- public boolean isEmpty() Checks whether the collection contains any elements.

- public boolean add(Object) Adds an element at the end of the collection.

- public boolean addAll(Collection) Adds an entire collection to this collection

- public boolean remove(Object) Removes a specified element from this collection

- public boolean removeAll(Collection) Removes an entire collection from this collection

- public boolean equals(Object) Compares two objects for equality

- public void clear() removes all of the elements from this collection

- public Object[] toArray() Returns an array containing elements in this collection.

- public boolean contains(Object) checks if the collection contains a specified element

- public boolean containsAll(Collection) Checks if the collection contains an entire collection

- public Iterator iterator() Returns an iterator over the elements in this collection

- public int hashcode() Returns the hash code value for this collection

- public boolean retainAll(Collection) Retains only the elements in this collection that are contained in the specified collection

| Method | Purpose |
|---|---|
| `add(E e)` | Inserts an element. |
| `addAll(Collection<? extends E> c)` | Inserts elements of another collection. |
| `remove(Object element)` | Removes an element. |
| `removeAll(Collection<?> c)` | Removes elements also found in c. |
| `removeIf(Predicate<? super E> filter)` | Removes elements that satisfy the predicate. |
| `retainAll(Collection<?> c)` | Retains elements also present in c. |
| `size()` | Returns the number of elements. |
| `clear()` | Removes all elements. |
| `contains(Object element)` | Searches for an element. |
| `iterator()` | Returns an iterator. |
| `toArray()` | Copies the elements to an array. |
| `isEmpty()` | Tests whether the collection is empty. |
| `equals(Object o)` | Tests equality. |
| `hashCode()` | Returns the hash code. |
| `stream()` | Returns a sequential stream with the collection as its source. |

*Source: Typed page 5, Handwritten pages 35–36.*

### Collection classes at a glance

| Class | Description and declaration from the notes, with syntax normalized |
|---|---|
| ArrayList | Implements List using a dynamic array. Example: `ArrayList<T> items = new ArrayList<T>();` |
| Vector | A growable array. `class Vector<E> extends AbstractList<E> implements List<E>, RandomAccess, Cloneable, Serializable` |
| Stack | Models a last-in, first-out stack. `class Stack<E> extends Vector<E>` |
| LinkedList | Stores separate linked nodes with data and links. Example: `LinkedList list = new LinkedList();` |
| PriorityQueue | Uses a priority heap with natural ordering or a comparator supplied at construction. `class PriorityQueue<E> extends AbstractQueue<E> implements Serializable` |
| ArrayDeque | Implements Deque with a resizable array and supports amortized constant-time insertion and removal at either end. `class ArrayDeque<E> extends AbstractCollection<E> implements Deque<E>, Cloneable, Serializable` |

*Source: Handwritten pages 37–38.*

**Checkpoint.** For an arrival log, a waiting line, a guest list with unique names, and a directory keyed by ID, name one suitable Java class for each and explain your choice.

### Original sources

[Original typed PDF](https://chatgpt.com/library?file_id=libfile_7583e530a1c08191b379c09079819aec&account_id=personal)

[Original scans](https://chatgpt.com/library?file_id=libfile_59140775c1008191bf54683effca4187&account_id=personal). The transcription below groups related pages, expands “SOP” to a Java print statement, and normalizes obvious spelling and variable-name slips. Where the notes give conflicting code or output, the discrepancy is identified.

The cover reads *Java unit03 handwritten Notes For B*, Object Oriented Programming, KIET Group of Institutions. The first notebook page is headed **Unit 04**.
