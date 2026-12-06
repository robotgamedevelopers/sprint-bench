// canary: sprint-corpus-086368ee-0907-4290-9007-6e11a5ba2967
interface CardTuple { Object[] elements(); }
record CardTuple2<T0, T1>(T0 item1, T1 item2) implements CardTuple {
    public Object[] elements() { return new Object[] {item1, item2}; }
}
