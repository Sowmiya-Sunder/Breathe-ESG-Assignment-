import React, { useEffect, useState } from "react";

import axios from "axios";

import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid
} from "recharts";

function App() {

  const [totalEmission, setTotalEmission] = useState(0);

  const [categoryData, setCategoryData] = useState([]);

  const [pendingRecords, setPendingRecords] = useState([]);

  useEffect(() => {

    fetchDashboardData();

  }, []);

  const fetchDashboardData = async () => {

    try {

      const totalRes = await axios.get(
        "http://127.0.0.1:8000/api/records/total-emissions/"
      );

      setTotalEmission(
        totalRes.data.total_emissions
      );

      const categoryRes = await axios.get(
        "http://127.0.0.1:8000/api/records/category-emissions/"
      );

      setCategoryData(categoryRes.data);

      const pendingRes = await axios.get(
        "http://127.0.0.1:8000/api/records/pending-records/"
      );

      setPendingRecords(pendingRes.data);

    } catch (error) {

      console.error(error);

    }
  };

  return (

    <div style={{ padding: "40px" }}>

      <h1>ESG Emission Dashboard</h1>

      <div
        style={{
          background: "#111827",
          color: "white",
          padding: "20px",
          borderRadius: "12px",
          width: "300px",
          marginBottom: "40px"
        }}
      >
        <h2>Total Emissions</h2>

        <h1>{totalEmission}</h1>
      </div>

      <h2>Category-wise Emissions</h2>

      <BarChart
        width={700}
        height={300}
        data={categoryData}
      >
        <CartesianGrid strokeDasharray="3 3" />

        <XAxis dataKey="category" />

        <YAxis />

        <Tooltip />

        <Bar dataKey="total_emissions" />
      </BarChart>

      <h2 style={{ marginTop: "50px" }}>
        Pending Records
      </h2>

      <table
        border="1"
        cellPadding="10"
        style={{
          borderCollapse: "collapse",
          marginTop: "20px"
        }}
      >
        <thead>
          <tr>
            <th>ID</th>
            <th>Category</th>
            <th>Quantity</th>
            <th>Emission</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>

          {pendingRecords.map((record) => (

            <tr key={record.id}>

              <td>{record.id}</td>

              <td>{record.category}</td>

              <td>{record.quantity}</td>

              <td>{record.emission_value}</td>

              <td>{record.status}</td>

            </tr>

          ))}

        </tbody>
      </table>

    </div>
  );
}

export default App;