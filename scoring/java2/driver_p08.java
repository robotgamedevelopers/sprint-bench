package schema;

// Referee driver for java2 p08-packet-structs-unions. Built as Driver.java beside
// the candidate's slot_p08-packet-structs-unions.java; speaks
// tools/line_bridge.py's token line. The tokens arrive as argv and as a
// matching line on stdin; the reply is the candidate's own line.
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;

public final class Driver {
    // trialInSolver is set just before the driver calls the solver. An exception after that is
    // the solver's (the driver's own checks before the call exit, never throw): a completed
    // observation, one reply the scorer reads as a named mismatch (tools/compare_cases.py
    // SOLVER_FAULTS), never a missing reply. One before it is rethrown: no record, a hold.
    private static boolean trialInSolver;

    public static void main(String[] args) throws Throwable {
        try {
            trialMain(args);
        } catch (Throwable t) {
            if (!trialInSolver) throw t;
            solverFault("exception");
        }
    }

    // The solver was called and failed: it threw, or returned a result of a shape its
    // contract never allows.
    private static void solverFault(String kind) {
        System.out.print("refuse solver_" + kind + "\n");
        System.out.flush();
        System.exit(0);
    }

    private static void trialMain(String[] args) throws Exception {
        BufferedReader reader = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String line = reader.readLine();
        if (line == null || !line.equals(String.join(" ", args))) System.exit(1);
        trialInSolver = true;
        String reply = P08.run(args);
        if (reply == null || reply.indexOf('\n') >= 0 || reply.indexOf('\r') >= 0) solverFault("wrong_shape");
        System.out.print(reply + "\n");
        System.out.flush();
    }
}
