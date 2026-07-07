test("Mock API Call", async () => {
  global.fetch = jest.fn(() =>
    Promise.resolve({
      json: () => Promise.resolve({ name: "John" })
    })
  );

  const response = await fetch();
  const data = await response.json();

  expect(data.name).toBe("John");
});