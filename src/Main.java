import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.Scanner;

public class Main {
    private static final Path SAVE_PATH = Path.of("errors.tsv");
    private static ArrayList<ErrorEntry> entries = new ArrayList<>();
    private static long nextId = 1;

    public static void main(String[] args) {
        System.out.println("Exam Practice Error Log");
        try {
            entries = new ArrayList<>(ErrorStorage.loadEntries(SAVE_PATH));
            for (ErrorEntry entry : entries) {
                nextId = Math.max(nextId, (long) entry.getId() + 1);
            }
        } catch (IOException error) {
            System.out.println("Could not load log: " + error.getMessage());
            return;
        }

        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;

            while (running) {
                System.out.println();
                System.out.println("1. Add a mistake");
                System.out.println("2. List mistakes");
                System.out.println("3. Mark a mistake reviewed");
                System.out.println("4. Show topic summary");
                System.out.println("5. Filter mistakes");
                System.out.println("6. Exit");
                System.out.print("Choose an option: ");

                if (!scanner.hasNextLine()) {
                    break;
                }

                String choice = scanner.nextLine().trim();

                switch (choice) {
                    case "1" -> running = addMistake(scanner);
                    case "2" -> listMistakes();
                    case "3" -> running = markReviewed(scanner);
                    case "4" -> running = showSummary(scanner);
                    case "5" -> running = filterMistakes(scanner);
                    case "6" -> running = false;
                    default -> System.out.println("Invalid choice.");
                }
            }
        }

        System.out.println("Goodbye.");
    }

    private static boolean addMistake(Scanner scanner) {
        if (nextId > Integer.MAX_VALUE) {
            System.out.println("Cannot add another mistake: ID limit reached.");
            return true;
        }

        String course = readRequiredText(scanner, "Course: ");
        if (course == null) {
            return false;
        }

        String topic = readRequiredText(scanner, "Topic: ");
        if (topic == null) {
            return false;
        }

        String note = readRequiredText(scanner, "Note: ");
        if (note == null) {
            return false;
        }

        ErrorEntry entry = new ErrorEntry((int) nextId, course, topic, note, false);
        ArrayList<ErrorEntry> proposed = new ArrayList<>(entries);
        proposed.add(entry);
        if (!saveChange(proposed)) {
            return true;
        }
        nextId++;

        System.out.println("Saved entry " + entry.getId() + ".");
        return true;
    }

    private static boolean markReviewed(Scanner scanner) {
        System.out.print("Entry ID: ");
        if (!scanner.hasNextLine()) {
            return false;
        }
        int id;
        try {
            id = ErrorEntry.parseId(scanner.nextLine().trim());
        } catch (IllegalArgumentException error) {
            System.out.println("Invalid ID.");
            return true;
        }

        for (int index = 0; index < entries.size(); index++) {
            ErrorEntry entry = entries.get(index);
            if (entry.getId() == id) {
                if (entry.isReviewed()) {
                    System.out.println("Entry " + id + " is already reviewed.");
                    return true;
                }
                ArrayList<ErrorEntry> proposed = new ArrayList<>(entries);
                proposed.set(index, entry.withReviewed());
                if (saveChange(proposed)) {
                    System.out.println("Marked entry " + id + " reviewed.");
                }
                return true;
            }
        }
        System.out.println("No entry with that ID.");
        return true;
    }

    private static boolean showSummary(Scanner scanner) {
        String course = readRequiredText(scanner, "Course: ");
        if (course == null) {
            return false;
        }
        String courseKey = normalize(course);
        HashMap<String, Integer> counts = new HashMap<>();
        for (ErrorEntry entry : entries) {
            if (!entry.isReviewed() && normalize(entry.getCourse()).equals(courseKey)) {
                String topicKey = normalize(entry.getTopic());
                counts.put(topicKey, counts.getOrDefault(topicKey, 0) + 1);
            }
        }
        if (counts.isEmpty()) {
            System.out.println("No unreviewed mistakes for this course.");
            return true;
        }
        ArrayList<Map.Entry<String, Integer>> ranked = new ArrayList<>(counts.entrySet());
        ranked.sort((first, second) -> {
            int byCount = Integer.compare(second.getValue(), first.getValue());
            return byCount != 0 ? byCount : first.getKey().compareTo(second.getKey());
        });
        for (Map.Entry<String, Integer> topic : ranked) {
            System.out.println(topic.getKey() + ": " + topic.getValue() + " unreviewed");
        }
        return true;
    }

    private static boolean filterMistakes(Scanner scanner) {
        String course = readText(scanner, "Course (blank for any): ", false);
        if (course == null) {
            return false;
        }
        String topic = readText(scanner, "Topic (blank for any): ", false);
        if (topic == null) {
            return false;
        }
        String status;
        while (true) {
            System.out.print("Status (any/reviewed/unreviewed): ");
            if (!scanner.hasNextLine()) {
                return false;
            }
            status = normalize(scanner.nextLine());
            if (status.equals("any") || status.equals("reviewed") || status.equals("unreviewed")) {
                break;
            }
            System.out.println("Use any, reviewed, or unreviewed.");
        }

        String courseKey = normalize(course);
        String topicKey = normalize(topic);
        ArrayList<ErrorEntry> matches = new ArrayList<>();
        for (ErrorEntry entry : entries) {
            boolean courseMatches = courseKey.isEmpty() || normalize(entry.getCourse()).equals(courseKey);
            boolean topicMatches = topicKey.isEmpty() || normalize(entry.getTopic()).equals(topicKey);
            boolean statusMatches = status.equals("any")
                    || (status.equals("reviewed") && entry.isReviewed())
                    || (status.equals("unreviewed") && !entry.isReviewed());
            if (courseMatches && topicMatches && statusMatches) {
                matches.add(entry);
            }
        }
        matches.sort((first, second) -> Integer.compare(first.getId(), second.getId()));
        if (matches.isEmpty()) {
            System.out.println("No matching mistakes.");
        } else {
            for (ErrorEntry entry : matches) {
                printEntry(entry);
            }
        }
        return true;
    }

    private static String normalize(String text) {
        return text.trim().toLowerCase(Locale.ROOT);
    }

    private static boolean saveChange(ArrayList<ErrorEntry> proposed) {
        try {
            ErrorStorage.saveEntries(SAVE_PATH, proposed);
            entries = proposed;
            return true;
        } catch (IOException error) {
            System.out.println("Could not save change: " + error.getMessage());
            return false;
        }
    }

    private static void listMistakes() {
        if (entries.isEmpty()) {
            System.out.println("No mistakes logged yet.");
            return;
        }

        ArrayList<ErrorEntry> sortedEntries = new ArrayList<>(entries);
        sortedEntries.sort((first, second) ->
                Integer.compare(first.getId(), second.getId()));
        for (ErrorEntry entry : sortedEntries) {
            printEntry(entry);
        }
    }

    private static void printEntry(ErrorEntry entry) {
        String status = entry.isReviewed() ? "Reviewed" : "Unreviewed";
        System.out.println("ID: " + entry.getId()
                + " | Course: " + entry.getCourse()
                + " | Topic: " + entry.getTopic()
                + " | Note: " + entry.getNote()
                + " | Status: " + status);
    }

    private static String readRequiredText(Scanner scanner, String prompt) {
        return readText(scanner, prompt, true);
    }

    private static String readText(Scanner scanner, String prompt, boolean required) {
        while (true) {
            System.out.print(prompt);

            if (!scanner.hasNextLine()) {
                return null;
            }

            String input = scanner.nextLine();

            try {
                return ErrorEntry.validateText(input, required);
            } catch (IllegalArgumentException error) {
                System.out.println(error.getMessage());
            }
        }
    }
}
