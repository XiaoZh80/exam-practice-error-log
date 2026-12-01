import java.util.ArrayList;
import java.util.Scanner;

public class Main {
    private static final ArrayList<ErrorEntry> entries = new ArrayList<>();
    private static long nextId = 1;

    public static void main(String[] args) {
        System.out.println("Exam Practice Error Log");
        System.out.println("Entries are kept in memory only for now.");

        try (Scanner scanner = new Scanner(System.in)) {
            boolean running = true;

            while (running) {
                System.out.println();
                System.out.println("1. Add a mistake");
                System.out.println("2. List mistakes");
                System.out.println("0. Exit");
                System.out.print("Choose an option: ");

                if (!scanner.hasNextLine()) {
                    break;
                }

                String choice = scanner.nextLine().trim();

                switch (choice) {
                    case "1" -> running = addMistake(scanner);
                    case "2" -> listMistakes();
                    case "0" -> running = false;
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
        entries.add(entry);
        nextId++;

        System.out.println("Mistake added. ID: " + entry.getId());
        return true;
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
        while (true) {
            System.out.print(prompt);

            if (!scanner.hasNextLine()) {
                return null;
            }

            String input = scanner.nextLine();

            if (input.contains("\t")) {
                System.out.println("Tabs are not allowed.");
                continue;
            }

            input = input.trim();

            if (input.isEmpty()) {
                System.out.println("This field cannot be blank.");
                continue;
            }

            return input;
        }
    }
}
