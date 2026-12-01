import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Arrays;
import java.util.List;
import java.util.stream.Stream;

public class StorageChecks {
    private static int passed;

    public static void main(String[] args) throws Exception {
        ErrorEntry first = new ErrorEntry(1, " Course ", " Topic ", "Note, \"quoted\" café 中文", false);
        ErrorEntry last = new ErrorEntry(Integer.MAX_VALUE, "Course", "Topic", "Last", true);
        Path bare = Path.of("errors.tsv");
        check(ErrorStorage.loadEntries(bare).isEmpty(), "Missing log loads empty");
        ErrorStorage.saveEntries(bare, List.of(last, first));
        List<ErrorEntry> loaded = ErrorStorage.loadEntries(bare);
        check(loaded.get(0).getId() == 1 && loaded.get(1).getId() == Integer.MAX_VALUE,
                "Bare relative path saves and orders numeric IDs");
        check(loaded.get(0).getCourse().equals("Course")
                && loaded.get(0).getNote().equals(first.getNote()), "Trimmed text and Unicode round-trip");
        byte[] original = Files.readAllBytes(bare);

        expectSaveFailure(bare, List.of(first, first));
        check(Arrays.equals(original, Files.readAllBytes(bare)), "Duplicate validation preserves destination");
        expectSaveFailure(bare, Arrays.asList(first, null));
        check(Arrays.equals(original, Files.readAllBytes(bare)), "Null-entry validation preserves destination");
        expectSaveFailure(bare, null);
        check(Arrays.equals(original, Files.readAllBytes(bare)), "Null-list validation preserves destination");

        Path missing = Path.of("missing-parent", "errors.tsv");
        expectSaveFailure(missing, List.of(first));
        check(!Files.exists(missing.getParent()), "Failed save does not create a parent directory");

        Path blocked = Files.createDirectory(Path.of("blocked"));
        Files.writeString(blocked.resolve("keep.txt"), "keep", StandardCharsets.UTF_8);
        expectSaveFailure(blocked, List.of(first));
        check(Files.readString(blocked.resolve("keep.txt")).equals("keep"), "Failed replacement preserves existing directory");
        try (Stream<Path> paths = Files.list(Path.of("."))) {
            check(paths.noneMatch(path -> path.getFileName().toString().matches("errors-.*\\.tmp")),
                    "Failed replacement cleans up its temporary file");
        }

        for (String invalid : List.of("", " ", "\tbad", "bad\t", "line\nbreak", "line\rbreak")) {
            try {
                new ErrorEntry(2, "Course", "Topic", invalid, false);
                throw new AssertionError("Invalid text accepted");
            } catch (IllegalArgumentException expected) {
                check(true, "Reject raw empty, tab or newline field");
            }
        }
        for (String invalid : List.of("0", "-1", "+1", "word", "2147483648", " 1 ")) {
            try {
                ErrorEntry.parseId(invalid);
                throw new AssertionError("Invalid ID accepted");
            } catch (IllegalArgumentException expected) {
                check(true, "Reject invalid decimal ID");
            }
        }
        System.out.println("Storage checks passed: " + passed);
    }

    private static void expectSaveFailure(Path path, List<ErrorEntry> entries) throws Exception {
        try {
            ErrorStorage.saveEntries(path, entries);
            throw new AssertionError("Save should fail: " + path);
        } catch (IOException expected) {
            check(true, "Save reports failure");
        }
    }

    private static void check(boolean condition, String message) {
        if (!condition) {
            throw new AssertionError(message);
        }
        passed++;
        System.out.println("PASS " + message);
    }
}
