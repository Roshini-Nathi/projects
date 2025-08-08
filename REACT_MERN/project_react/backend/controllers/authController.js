const User = require("../model/user");
const bcrypt = require("bcryptjs");
const jwt = require("jsonwebtoken");
exports.registerUser = async (req ,res) => {
    const {name,email,password} = req.body;
    try{
        const existing = await User.findone({email});
        if (existing) return res.status(400).json({msg: "user already registered"});
        const hashed = await bcrypt.hash(password, 10);
        const user = new User({naem, email, password : hashed});
        await user.save();
        res.status(201).json({msg :"Registered successfully"});
    } catch(err) {
        res.status(500).json({msg : err.message});
    }
};
exports.loginUser = async(req, res) => {
    const{ name, email, password} = req.body;
    try{
        const user = await User.findone({email});
        if( !user) return res.status(404).json({msg: "user not found"});
        const match = await bcrypt.compare(password, user.password);
        if (!match) return res.status(401).json({msg: "Invalid credentials"});
        const token = jwt.sign({id : user._id},process.env.JWT_SECRET,{expiresIn:"1d"});
        res.json({token, user: {id : user._id, name : user.name,email : user.email}})
    }catch(err){
        res.status(500).json({ msg: err.message});

    }
}