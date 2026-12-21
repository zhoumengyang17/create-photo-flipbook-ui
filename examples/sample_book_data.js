// Example only. Copy this file to <book>/book-data.js and replace the page
// files with real exports from assets/pages/. Unquoted keys, comments,
// single quotes and trailing commas are valid and parsed by verify_book.py.
window.PHOTOBOOK = {
  id: "sample-book",
  title: "Sample Photobook (demo metadata only)",
  pageWidth: 940,
  pageHeight: 1254,
  frontCover: { file: "cover-right.png", alt: "Front cover (replace me)" },
  spreads: [
    {
      id: "s01",
      left: { file: "s01-left.png", alt: "Left page of spread 1 (replace me)" },
      right: { file: "s01-right.png", alt: "Right page of spread 1 (replace me)" },
    },
  ],
  backCover: { file: "cover-left.png", alt: "Back cover (replace me)" },
};