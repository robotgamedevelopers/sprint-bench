// canary: sprint-corpus-dc453db3-add8-424a-97ba-1a81aa34f0a8
// SPDX-License-Identifier: AGPL-3.0-or-later
import com.sun.source.tree.ClassTree;
import com.sun.source.tree.CompilationUnitTree;
import com.sun.source.util.JavacTask;
import java.net.URI;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Set;
import javax.lang.model.element.Modifier;
import javax.lang.model.element.TypeElement;
import javax.lang.model.type.TypeKind;
import javax.lang.model.util.ElementFilter;
import javax.tools.Diagnostic;
import javax.tools.DiagnosticCollector;
import javax.tools.JavaFileObject;
import javax.tools.SimpleJavaFileObject;
import javax.tools.ToolProvider;

/** Compile the unmodified submission under its Java filename and record its launcher class. */
class BuildStdio {
    static JavaFileObject source(String filename, String content) {
        return new SimpleJavaFileObject(URI.create("string:///" + filename), JavaFileObject.Kind.SOURCE) {
            public CharSequence getCharContent(boolean ignoreEncodingErrors) { return content; }
        };
    }

    static void requireCompiled(DiagnosticCollector<JavaFileObject> messages) {
        for (var diagnostic : messages.getDiagnostics()) {
            if (diagnostic.getKind() == Diagnostic.Kind.ERROR) {
                throw new IllegalArgumentException(diagnostic.toString());
            }
        }
    }

    static void entries(JavacTask task, TypeElement type, List<TypeElement> found) {
        var elements = task.getElements();
        var types = task.getTypes();
        var strings = types.getArrayType(elements.getTypeElement("java.lang.String").asType());
        for (var method : ElementFilter.methodsIn(elements.getAllMembers(type))) {
            if (method.getSimpleName().contentEquals("main")
                    && method.getModifiers().containsAll(Set.of(Modifier.PUBLIC, Modifier.STATIC))
                    && method.getReturnType().getKind() == TypeKind.VOID
                    && method.getParameters().size() == 1
                    && types.isSameType(types.erasure(method.getParameters().get(0).asType()), strings)) {
                found.add(type);
                break;
            }
        }
        for (var nested : ElementFilter.typesIn(type.getEnclosedElements())) entries(task, nested, found);
    }

    static TypeElement entry(List<TypeElement> entries) {
        var topLevel = entries.stream().filter(t -> !t.getNestingKind().isNested()).toList();
        for (var type : topLevel) if (type.getSimpleName().contentEquals("Main")) return type;
        for (var type : topLevel) if (type.getModifiers().contains(Modifier.PUBLIC)) return type;
        if (topLevel.size() == 1) return topLevel.get(0);
        if (entries.size() == 1) return entries.get(0);
        throw new IllegalArgumentException("Expected one Java entry class with public static void main(String[]).");
    }

    public static void main(String[] args) throws Exception {
        var compiler = ToolProvider.getSystemJavaCompiler();
        var diagnostics = new DiagnosticCollector<JavaFileObject>();
        var options = List.of("--release", "21", "-proc:none", "-d", "tests/classes");
        String content = Files.readString(Path.of("Main.java"));
        try (var files = compiler.getStandardFileManager(diagnostics, null, null)) {
            var parser = (JavacTask) compiler.getTask(null, files, diagnostics, options, null,
                    List.of(source("Main.java", content)));
            CompilationUnitTree unit = parser.parse().iterator().next();
            requireCompiled(diagnostics);
            String filename = "Main.java";
            for (var declaration : unit.getTypeDecls()) {
                if (declaration instanceof ClassTree type && type.getModifiers().getFlags().contains(Modifier.PUBLIC)) {
                    filename = type.getSimpleName() + ".java";
                    break;
                }
            }
            var task = (JavacTask) compiler.getTask(null, files, diagnostics, options, null,
                    List.of(source(filename, content)));
            var declared = task.analyze();
            requireCompiled(diagnostics);
            var found = new ArrayList<TypeElement>();
            for (var type : ElementFilter.typesIn(declared)) entries(task, type, found);
            String binaryName = task.getElements().getBinaryName(entry(found)).toString();
            task.generate();
            requireCompiled(diagnostics);
            Files.writeString(Path.of("tests/java-main.args"), binaryName + "\n");
        }
    }
}

