/* Bridged driver for the token slots. It verifies the stdin line matches
   argv, hands the tokens to the candidate's Run and prints its reply. */
using System;
using System.IO;

namespace Schema
{
    public static class Driver
    {
        // trialInSolver is set just before the driver calls the solver. An exception after that is
        // the solver's (the driver's own checks before the call return or exit, never throw): a
        // completed observation, one reply the scorer reads as a named mismatch
        // (tools/compare_cases.py SOLVER_FAULTS), never a missing reply. One before it is not
        // caught: no record, a hold.
        static bool trialInSolver;

        public static int Main(string[] args)
        {
            try
            {
                return TrialMain(args);
            }
            catch (Exception) when (trialInSolver)
            {
                return SolverFault("exception");
            }
        }

        // The solver was called and failed: it threw, or returned a result of a shape its
        // contract never allows.
        static int SolverFault(string kind)
        {
            Console.Out.Write("refuse solver_" + kind + "\n");
            Console.Out.Flush();
            return 0;
        }

        static int TrialMain(string[] args)
        {
            string line = Console.In.ReadLine();
            if (line == null || line != string.Join(" ", args)) return 1;
            trialInSolver = true;
            string reply = P08PacketStructsUnions.Run(args);
            if (reply == null || reply.IndexOf('\n') >= 0 || reply.IndexOf('\r') >= 0) return SolverFault("wrong_shape");
            Console.Out.Write(reply + "\n");
            return 0;
        }
    }
}
