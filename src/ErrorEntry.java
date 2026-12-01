public class ErrorEntry {
    private final int id;
    private final String course;
    private final String topic;
    private final String note;
    private final boolean reviewed;

    public ErrorEntry(int id, String course, String topic,
                      String note, boolean reviewed) {
        if (id <= 0) {
            throw new IllegalArgumentException("Invalid ID.");
        }
        this.id = id;
        this.course = validateText(course);
        this.topic = validateText(topic);
        this.note = validateText(note);
        this.reviewed = reviewed;
    }

    public int getId() {
        return id;
    }

    public String getCourse() {
        return course;
    }

    public String getTopic() {
        return topic;
    }

    public String getNote() {
        return note;
    }

    public boolean isReviewed() {
        return reviewed;
    }

    public ErrorEntry withReviewed() {
        return new ErrorEntry(id, course, topic, note, true);
    }

    public static String validateText(String text) {
        return validateText(text, true);
    }

    public static String validateText(String text, boolean required) {
        if (text == null) {
            throw new IllegalArgumentException("This field cannot be blank.");
        }
        if (text.contains("\t")) {
            throw new IllegalArgumentException("Tabs are not allowed.");
        }
        if (text.contains("\n") || text.contains("\r")) {
            throw new IllegalArgumentException("Line breaks are not allowed.");
        }
        String trimmed = text.trim();
        if (required && trimmed.isEmpty()) {
            throw new IllegalArgumentException("This field cannot be blank.");
        }
        return trimmed;
    }

    public static int parseId(String text) {
        if (text == null || !text.matches("[0-9]+")) {
            throw new IllegalArgumentException("Invalid ID.");
        }
        try {
            int id = Integer.parseInt(text);
            if (id <= 0) {
                throw new IllegalArgumentException("Invalid ID.");
            }
            return id;
        } catch (NumberFormatException error) {
            throw new IllegalArgumentException("Invalid ID.");
        }
    }
}
