import java.io.BufferedWriter;
import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.AtomicMoveNotSupportedException;
import java.nio.file.Files;
import java.nio.file.NoSuchFileException;
import java.nio.file.Path;
import java.nio.file.StandardCopyOption;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashSet;
import java.util.List;

public class ErrorStorage {
    private static final String HEADER = "id\tcourse\ttopic\tnote\treviewed";

    public static List<ErrorEntry> loadEntries(Path path) throws IOException {
        List<String> lines;
        try {
            lines = Files.readAllLines(path, StandardCharsets.UTF_8);
        } catch (NoSuchFileException error) {
            return new ArrayList<>();
        } catch (IOException error) {
            throw new IOException(path + ": " + error.getMessage(), error);
        }

        ArrayList<ErrorEntry> loaded = new ArrayList<>();
        if (lines.isEmpty()) {
            return loaded;
        }
        if (!HEADER.equals(lines.get(0))) {
            throw invalidRow(path, 1, "Invalid header.");
        }

        HashSet<Integer> ids = new HashSet<>();
        for (int index = 1; index < lines.size(); index++) {
            String[] fields = lines.get(index).split("\t", -1);
            if (fields.length != 5) {
                throw invalidRow(path, index + 1, "Expected exactly five tab-separated fields.");
            }
            try {
                int id = ErrorEntry.parseId(fields[0]);
                if (!ids.add(id)) {
                    throw new IllegalArgumentException("Duplicate ID.");
                }
                if (!fields[4].equals("true") && !fields[4].equals("false")) {
                    throw new IllegalArgumentException("Review status must be true or false.");
                }
                loaded.add(new ErrorEntry(id, fields[1], fields[2], fields[3],
                        fields[4].equals("true")));
            } catch (IllegalArgumentException error) {
                throw invalidRow(path, index + 1, error.getMessage());
            }
        }
        loaded.sort(Comparator.comparingInt(ErrorEntry::getId));
        return loaded;
    }

    public static void saveEntries(Path path, List<ErrorEntry> entries) throws IOException {
        ArrayList<ErrorEntry> sorted = validatedCopy(entries);
        Path destination = path.toAbsolutePath().normalize();
        Path parent = destination.getParent();
        if (parent == null) {
            throw new IOException("The save path has no parent directory: " + destination);
        }

        Path temporary = Files.createTempFile(parent, "errors-", ".tmp");
        try {
            try (BufferedWriter writer = Files.newBufferedWriter(temporary, StandardCharsets.UTF_8)) {
                writer.write(HEADER);
                writer.newLine();
                for (ErrorEntry entry : sorted) {
                    writer.write(entry.getId() + "\t" + entry.getCourse() + "\t"
                            + entry.getTopic() + "\t" + entry.getNote() + "\t"
                            + entry.isReviewed());
                    writer.newLine();
                }
            }
            try {
                Files.move(temporary, destination, StandardCopyOption.ATOMIC_MOVE,
                        StandardCopyOption.REPLACE_EXISTING);
            } catch (AtomicMoveNotSupportedException error) {
                Files.move(temporary, destination, StandardCopyOption.REPLACE_EXISTING);
            }
        } finally {
            try {
                Files.deleteIfExists(temporary);
            } catch (IOException cleanupError) {
            }
        }
    }

    private static ArrayList<ErrorEntry> validatedCopy(List<ErrorEntry> entries) throws IOException {
        if (entries == null) {
            throw new IOException("Entry list cannot be null.");
        }
        ArrayList<ErrorEntry> copy = new ArrayList<>();
        HashSet<Integer> ids = new HashSet<>();
        for (ErrorEntry entry : entries) {
            if (entry == null) {
                throw new IOException("An entry cannot be null.");
            }
            try {
                ErrorEntry checked = new ErrorEntry(entry.getId(), entry.getCourse(),
                        entry.getTopic(), entry.getNote(), entry.isReviewed());
                if (!ids.add(checked.getId())) {
                    throw new IllegalArgumentException("Duplicate ID.");
                }
                copy.add(checked);
            } catch (IllegalArgumentException error) {
                throw new IOException("Invalid entry: " + error.getMessage(), error);
            }
        }
        copy.sort(Comparator.comparingInt(ErrorEntry::getId));
        return copy;
    }

    private static IOException invalidRow(Path path, int line, String reason) {
        return new IOException(path + ", line " + line + ": " + reason);
    }
}
